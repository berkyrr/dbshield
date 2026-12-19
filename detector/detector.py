import re
import time
import pyodbc

CONN = 'DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;Trusted_Connection=yes;TrustServerCertificate=yes'

PATTERNS = [
    (re.compile(r'union\s+select', re.I), 'UNION SELECT'),
    (re.compile(r"'\s*or\s*'?1'?\s*=\s*'?1", re.I), 'Tautology (OR 1=1)'),
    (re.compile(r'waitfor\s+delay', re.I), 'Time-based blind (WAITFOR DELAY)'),
    (re.compile(r'sys\.(tables|objects|columns)|information_schema', re.I), 'Schema enumeration'),
    (re.compile(r'--\s*$'), 'SQL comment truncation'),
]

IGNORE_IF_CONTAINS = ['spt_datatype_info_view', 'sys.fn_get_audit_file']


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
            alert = check_sqli(r.statement)
            if alert:
                print(f"[ALARM] {r.event_time} user={r.server_principal_name} rule={alert['detail']}")
                print(f"        statement: {r.statement[:200]}")
            last_time = r.event_time
        time.sleep(2)


if __name__ == '__main__':
    main()
