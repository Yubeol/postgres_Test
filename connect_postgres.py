import pandas as pd
from sqlalchemy import create_engine, text

connect = create_engine('postgresql://admin:1111@localhost:5432/mydb')

table = [
    {"name": "John", "age": 25},
    {"name": "Michael", "age": 26},
    {"name": "Sarah", "age": 27},
    {"name": "Betty", "age": 28}
]

if __name__ == '__main__':
    sql = text('''
        delete from scores cascade;
    ''')
    with connect.connect() as conn:
        conn.execute(sql)
        conn.commit()
    exit()

    sql = text('''
        update scores set english = 100 where name = 'Peter';
    ''')
    with connect.connect() as conn:
        conn.execute(sql)
        conn.commit()
    exit()

    sql = text('''
        insert into scores (name, english, korean) values ('Peter', 90, 80);
    ''')
    with connect.connect() as conn:
        conn.execute(sql)
        conn.commit()
    exit()

    sql = '''
        create table if not exists scores (
            id serial primary key,
            name varchar(20),
            english integer,
            korean integer
        );    
    '''
    with connect.connect() as conn:
        conn.execute(text(sql))
        conn.commit()
    exit()

    students = pd.DataFrame(table)
    students.to_sql('student_table', con=connect, if_exists='replace', index=False)
    students = pd.read_sql_table('student_table', con=connect)
    print(students)
