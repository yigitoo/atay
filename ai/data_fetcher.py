import pymysql.cursors
import pymysql as sql

try:
    conn = sql.connect(
        host='localhost',
        user='root',
        password='******',
        db='atay',

        cursorclass=pymysql.cursors.DictCursor
    )

    cursor = conn.cursor()
    table_names = [
        'users',
        'structures',
        'card_statuses',
        'card_datasets',
    ]
    table_name = table_names[-1]

    sql_query = 'SELECT * FROM %s' % table_name
    cursor.execute(sql_query)
    records = cursor.fetchall()

    print('Total rows count: %d records' % len(records))

    for row in records:
        pass #@TODO: Implement here later...

    cursor.close()

except pymysql.Error as err:
    print("Error reading data from MySQL table\nErr: ", err)
finally:
    if conn.is_connected():
        conn.close()
        cursor.close()
        print('MySQ L connection is closed.')

