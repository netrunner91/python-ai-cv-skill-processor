import pyodbc

class Skill:
    def __init__(self,name):
        self.name = name


class SkillFileReader:
    def __init__(self,filename):
        self.filename = filename

    def read_skills(self):
        skills = []
        with open(self.filename, 'r') as file:
            for line in file:
                skill_name = line.strip()
                if skill_name:
                    skills.append(Skill(skill_name))
        return skills

class SkillDbReader:
    def __init__(self,connectionString, tableName, columnName):
        self.connectionString = connectionString
        self.tableName = tableName
        self.columnName = columnName
    
    def read_skills(self):
        conn = None
        try:
            conn = pyodbc.connect(self.connectionString)
            cursor = conn.cursor()
            query = f"SELECT {self.columnName} FROM {self.tableName}"
            cursor.execute(query)
            skills = []
            for row in cursor.fetchall():
                skill_name = row[0]
                if skill_name:
                    skills.append(Skill(skill_name))
            return skills
        except Exception as e:
            print(f"An error occurred: {e}")
            print(pyodbc.drivers())
            return []