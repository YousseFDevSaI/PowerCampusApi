from django.db import connection


class General:
    
    
        
    def get_current_period(self):
        with connection.cursor() as cursor:
            query = """
                SELECT TOP 1
                    ABT_SETTINGS.SETTING
                FROM ABT_SETTINGS 
                WHERE ABT_SETTINGS.LABEL_NAME = 'CURRENT_YT'
            """
            cursor.execute(query)
            rows = cursor.fetchall()[0]
            return rows
        
    def get_section_events(self, event_id, section, event_sub_type):
        currentYear, currentTerm =str(self.get_current_period()[0]).split("/")
        with connection.cursor() as cursor:
            event_key_query = """
                SELECT TOP 1 [CALENDARDET_EVENT_KEY]
                FROM [PCDB_PROD].[dbo].[SECTIONSCHEDULE]
                WHERE EVENT_ID = '{}'
                AND ACADEMIC_TERM = '{}'
                AND ACADEMIC_YEAR = '{}'
                AND SECTION = '{}'
                AND [EVENT_SUB_TYPE] = '{}'
            """.format(event_id, currentTerm, currentYear, section, event_sub_type)
            cursor.execute(event_key_query)
            event_key = cursor.fetchall()
            if event_key:
                event_key = event_key[0]
            else:
                return []
            

            event_query = """
                SELECT TOP (1000)
                [CALENDAR_DATE]
                ,[EVENT_KEY]
                ,[BUILDING_CODE]
                ,[ROOM_ID]
                ,[START_TIME]
                ,[END_TIME]
                ,[DAY_OF_WEEK]

            FROM [PCDB_PROD].[dbo].[CALENDAR]
            WHERE EVENT_KEY = '{}'
            """.format(int(event_key[0]))
            cursor.execute(event_query)
            rows = cursor.fetchall()
            events = [{
                "eventId": event_id,
                "eventSubType": event_sub_type,
                "section": section,
                "calendarDate": row[0].strftime('%d-%m-%Y') if row[0] else None,
                "buildingCode": row[2],
                "roomId": row[3],
                "startTime": row[4].strftime('%H:%M:%S') if row[4] else None,
                "endTime": row[5].strftime('%H:%M:%S') if row[5] else None,
                "dayOfWeek": row[6]
            } for row in rows]
            
            return events
        
