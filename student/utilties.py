from django.db import connection
from general.utilties import General
from datetime import datetime



class Student:
    
        
    
    def get_student_id(self, email):
        with connection.cursor() as cursor:
            query = """
                SELECT [PeopleOrgId]
                FROM EmailAddress
                WHERE [Email] = '{}'
                """.format(email) 
            cursor.execute(query)
            rows = cursor.fetchall()[0][0]
        return rows

    def get_student_sections(self, studentId):
        general = General()
        currentYear, currentTerm =str(general.get_current_period()[0]).split("/")
        
        with connection.cursor() as cursor:
            query = """
                SELECT DISTINCT
                [EVENT_ID]
                ,[EVENT_SUB_TYPE]
                ,[SECTION]
                ,[START_DATE]
                ,[END_DATE]
                ,[EVENT_LONG_NAME]

            FROM [PCDB_PROD].[dbo].[TRANSCRIPTDETAIL]
            WHERE PEOPLE_ID = '{}'
            AND ACADEMIC_TERM = '{}'
            AND ACADEMIC_YEAR = '{}'
                """.format(studentId, currentTerm, currentYear)
            cursor.execute(query)
            rows = cursor.fetchall()
            
            sections = [{
                    "eventId": row[0],
                    "eventSubType": row[1],
                    "section": row[2],
                    "startDate": row[3].strftime('%d-%m-%Y') ,
                    "endDate": row[4].strftime('%d-%m-%Y') ,
                    "eventLongName": row[5]
                } for row in rows]
         
        sections.sort(key=lambda x: datetime.strptime(x["startDate"], "%d-%m-%Y"))
                
        return sections
    
    def get_section_events(self, studentId):
        general = General()
        sections = self.get_student_sections(studentId)
        for section in sections:
            events = general.get_section_events(section["eventId"], section["section"], section["eventSubType"])
            # Sort events by date if they have a date field
            events.sort(key=lambda e: datetime.strptime(e["calendarDate"], "%d-%m-%Y"))
            section["events"] = events
        return sections
    
    def get_student_grades(self, studentId):
        with connection.cursor() as cursor:
            query = """SELECT TOP (1000) 
      [ACADEMIC_YEAR]
      ,[ACADEMIC_TERM]
      ,[ACADEMIC_SESSION]
      ,[EVENT_ID]
      ,[EVENT_SUB_TYPE]
      ,[SECTION]
      ,[START_DATE]
      ,[END_DATE]
      ,[EVENT_LONG_NAME]
      ,[FINAL_GRADE]
	  ,REPEATED
  FROM [PCDB_PROD].[dbo].[TRANSCRIPTDETAIL]
  WHERE [PEOPLE_ID] = '{}'
  AND EVENT_SUB_TYPE = 'LECT'
  AND ADD_DROP_WAIT = 'A'
""".format(studentId)
            cursor.execute(query)
            rows = cursor.fetchall()
            grades = [{
                "academicYear": row[0],
                "academicTerm": row[1],
                "academicSession": row[2],
                "eventId": row[3],
                "eventSubType": row[4],
                "section": row[5],
                "startDate": row[6].strftime('%d-%m-%Y'),
                "endDate": row[7].strftime('%d-%m-%Y'),
                "eventLongName": row[8],
                "finalGrade": row[9]
            } for row in rows]
            return grades
        
    
    def get_student_balance(self, studentId):
        with connection.cursor() as cursor:
            query = """
                SELECT TOP (1000) 
    cc.[CHARGE_CREDIT_TYPE],
    cc.[AMOUNT],   
	cs.[CODE_XVAL]
        FROM CHARGECREDIT AS cc
        INNER JOIN CODE_SUMMARYTYPE AS cs 
            ON cc.[SUMMARY_TYPE] = cs.[CODE_VALUE_KEY]
        WHERE 1=1 AND REVERSED = 'N' AND VOID_FLAG = 'N'
		AND [PEOPLE_ORG_ID] = '{}'
                """.format(studentId)
            cursor.execute(query)
            rows = cursor.fetchall()
            
            # Initialize balance tracking for each currency
            balance_by_currency = {}
            
            # Process each row and calculate totals by currency
            for row in rows:
                charge_type = row[0]  # CHARGE_CREDIT_TYPE (C, D, R)
                amount = float(row[1])  # AMOUNT
                currency = row[2]  # CODE_XVAL (EGP, EUR, etc.)
                
                # Initialize currency if not exists
                if currency not in balance_by_currency:
                    balance_by_currency[currency] = {
                        'currency': currency,
                        'creditTotal': 0.0,  # Credits
                        'debitTotal': 0.0,  # Debits
                        'receiptsTotal': 0.0,  # Refunds
                        'net_balance': 0.0
                    }
                
                # Add amount to appropriate total based on charge type
                if charge_type == 'C':  # Credit
                    balance_by_currency[currency]['creditTotal'] += amount
                elif charge_type == 'D':  # Debit
                    balance_by_currency[currency]['debitTotal'] += amount
                elif charge_type == 'R':  # Refund
                    balance_by_currency[currency]['receiptsTotal'] += amount
                
                # Calculate net balance: ctotal - dtotal - rtotal
                balance_by_currency[currency]['net_balance'] = (
                    balance_by_currency[currency]['creditTotal'] - 
                    balance_by_currency[currency]['debitTotal'] - 
                    balance_by_currency[currency]['receiptsTotal']
                )
            
            # Convert to list format for easier consumption
            balance_list = list(balance_by_currency.values())
            
            return balance_list
        
    def get_student_details(self, email):
        with connection.cursor() as cursor:
            query = """
            SELECT DISTINCT 
                P.PEOPLE_ID,
                P.PersonId,
                CONVERT(nvarchar(10), P.CREATE_DATE, 103) AS 'CREATE DATE',
                CODE_APPDECISION.LONG_DESC AS 'APPDECISION',
                P.FIRST_NAME,
                P.MIDDLE_NAME,
                P.LAST_NAME,
                ISNULL(UD.ARABIC_FIRSTNAME, '') + ' ' + ISNULL(UD.ARABIC_MIDDLENAME, ' ') + ' ' + ISNULL(UD.ARABIC_LASTNAME, ' ') AS 'ARABICNAME',
                (SELECT TOP 1 email FROM emailaddress WHERE peopleorgid = P.PEOPLE_ID AND EmailType='UNI') AS 'Personal Email',
                CONVERT(nvarchar(10), P.BIRTH_DATE, 103) AS 'BIRTH DATE',
                CASE WHEN DEMOGRAPHICS.GENDER = 'M' THEN 'Male' WHEN DEMOGRAPHICS.GENDER = 'F' THEN 'Female' END AS 'GENDER',
                P.GOVERNMENT_ID,
                ACADEMIC.COUNSELOR,
                ACADEMIC.PROGRAM,
                COLLEGE,
                ACADEMIC.ACADEMIC_year,
                ACADEMIC.CREATE_DATE,
                ACADEMIC.ADMIT_YEAR,
                ACADEMIC.ADMIT_TERM,
                CASE 
                    WHEN ORGANIZATION.ORG_NAME_1 IS NULL THEN EDUCATION.OtherInstitutionName 
                    WHEN ORGANIZATION.ORG_NAME_1 IS NOT NULL THEN ORGANIZATION.ORG_NAME_1 
                END AS 'Institution Name',
                CU1.LONG_DESC AS 'HighSchoolCertificate',
                CU2.LONG_DESC AS 'CURRICULUM',
                CU2.isHighSchoolCertificate AS 'Flag cur',
                CODE_APPSTATUS.LONG_DESC AS 'Offer Status'
            FROM PEOPLE P
            JOIN PEOPLETYPE ON PEOPLETYPE.PEOPLE_ID = P.PEOPLE_ID
            JOIN ACADEMIC ON ACADEMIC.PEOPLE_ID = P.PEOPLE_ID
            LEFT JOIN DEMOGRAPHICS ON DEMOGRAPHICS.PEOPLE_ID = P.PEOPLE_ID
            LEFT JOIN EDUCATION ON EDUCATION.PEOPLE_ID = P.PEOPLE_ID
            LEFT JOIN ORGANIZATION ON EDUCATION.ORG_CODE_ID = ORGANIZATION.ORG_CODE_ID
            LEFT JOIN CODE_CURRICULUM CU1 ON CU1.CODE_VALUE_KEY = EDUCATION.CURRICULUM
            LEFT JOIN CODE_CURRICULUM CU2 ON CU2.CODE_VALUE_KEY = ACADEMIC.CURRICULUM
            LEFT JOIN CODE_APPSTATUS ON CODE_APPSTATUS.CODE_VALUE_KEY = ACADEMIC.APP_STATUS
            LEFT JOIN CODE_COLLEGE ON CODE_COLLEGE.CODE_VALUE = ACADEMIC.COLLEGE
            LEFT JOIN NOTES ON NOTES.PEOPLE_ORG_ID = P.PEOPLE_ID
            LEFT JOIN USERDEFINEDIND UD ON UD.PEOPLE_ID = P.PEOPLE_ID
            LEFT JOIN PEOPLEEMERGENCY PE ON PE.PEOPLE_ID = P.PEOPLE_ID
            LEFT JOIN CODE_RELATIONSHIP ON CODE_RELATIONSHIP.CODE_VALUE_KEY = PE.EMG_CONTACT1_REL
            LEFT JOIN GOVERNMENT ON GOVERNMENT.PEOPLE_CODE_ID = P.PEOPLE_CODE_ID
            LEFT JOIN CODE_APPDECISION ON CODE_APPDECISION.CODE_VALUE_KEY = ACADEMIC.APP_DECISION
            WHERE (SELECT TOP 1 email FROM emailaddress WHERE peopleorgid = P.PEOPLE_ID AND EmailType='UNI') = '{}'
            ORDER BY ACADEMIC.CREATE_DATE DESC
            """.format(email)
            cursor.execute(query)
            rows = cursor.fetchall()
            # Map the SQL query columns to dictionary keys, matching the SELECT order and aliases
            if rows:
                details = [{
                    "PEOPLE_ID": rows[0][0],
                    "PersonId": rows[0][1],
                    "CREATE_DATE": rows[0][2],
                    "APPDECISION": rows[0][3],
                    "FIRST_NAME": rows[0][4],
                    "MIDDLE_NAME": rows[0][5],
                    "LAST_NAME": rows[0][6],
                    "ARABICNAME": rows[0][7],
                    "Personal_Email": rows[0][8],
                    "BIRTH_DATE": rows[0][9],
                    "GENDER": rows[0][10],
                    "GOVERNMENT_ID": rows[0][11],
                    "COUNSELOR": rows[0][12],
                    "PROGRAM": rows[0][13],
                    "COLLEGE": rows[0][14],
                    "ACADEMIC_YEAR": rows[0][15],
                    "ACADEMIC_CREATE_DATE": rows[0][16],
                    "ADMIT_YEAR" : rows[0][17],
                    "ADMIT_TERM" : rows[0][18],
                    "Institution Name": rows[0][19],
                    "HighSchoolCertificate": rows[0][20],
                    "CURRICULUM": rows[0][21],
                    "Flag cur": rows[0][22],
                    "Offer Status": rows[0][23]
                }]
            else:
                details = []
            return details