import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "2WvmXoDXo3ugqhk.root",
        password = "sbyXTtgyAX2bwKwg",
        database = "student_task_manager",
        port = 4000
    )

    return connection