import re
import time
import pyodbc
from win11toast import toast

CONN = 'DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;Trusted_Connection=yes;TrustServerCertificate=yes'
COOLDOWN_SECONDS = 30
MAX_SEEN = 2000

PATTERNS = [
    (re.compile(r'union\s+select', re.I), 'UNION SELECT'),
    (re.compile(r"'\s*or\s*'?1'?\s*=\s*'?1", re.I), 'Tautology (OR 1=1)'),
    (re.compile(r'waitfor\s+delay', re.I), 'Time-based blind (WAITFOR DELAY)'),
    (re.compile(r'sys\.(tables|objects|columns)|information_schema', re.I), 'Schema enumeration'),
]

IGNORE_IF_CONTAINS = [
    'spt_datatype_info_view',
    'sys.fn_get_audit_file',
    'sys.sp_',
    'sys.databases',
]

_last_alert_time = {}
_seen = set()
_seen_order = []


def check_sqli(statement):
    if not statement:
        return None
    for ignore in IGNORE_IF_CONTAINS:
        if ignore in statement:
            return None
    for pattern, label in PATTERNS:
        if pattern.search(statement):
            return {'rule': 'SQLI_SIGNATURE', 'detail': label}
    return None


def already_seen(key):
    if key in _seen:
        return True
    _seen.add(key)
    _seen_order.append(key)
    if len(_seen_order) > MAX_SEEN:
        oldest = _seen_order.pop(0)
        _seen.discard(oldest)
    return False


def should_alert(rule_key):
    now = time.time()
    last = _last_alert_time.get(rule_key, 0)
    if now - last < COOLDOWN_SECONDS:
        return False
    _last_alert_time[rule_key] = now
    return True


def send_notification(title, message):
    try:
        toast(title, message)
    except Exception as e:
        print(f'Bildirim gonderim hatasi: {e}')


def main():
    conn = pyodbc.connect(CONN, autocommit=True)
    last_time = '1900-01-01'
    print('Detector basladi, C:\\SqlAudit izleniyor...')
    while True:
        cur = conn.cursor()
        cur.execute(
            "SELECT event_time, server_principal_name, statement "
            "FROM sys.fn_get_audit_file('C:\\SqlAudit\\*.sqlaudit', DEFAULT, DEFAULT) "
            "WHERE event_time > ? ORDER BY event_time",
            last_time,
        )
        rows = cur.fetchall()
        for r in rows:
            record_key = (str(r.event_time), r.server_principal_name, r.statement)
            if already_seen(record_key):
                last_time = r.event_time
                continue
            alert = check_sqli(r.statement)
            if alert:
                key = f"{r.server_principal_name}:{alert['detail']}"
                print(f"[ALARM] {r.event_time} user={r.server_principal_name} rule={alert['detail']}")
                if should_alert(key):
                    send_notification(
                        f"DBShield Alarm: {alert['detail']}",
                        f"Kullanici: {r.server_principal_name}\nSorgu: {r.statement[:150]}"
                    )
            last_time = r.event_time
        time.sleep(2)


if __name__ == '__main__':
    main()