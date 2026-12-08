# Leland Dunwoodie
# Create SQL Query based on patient data with loop

########### test

#ControlData = open('Control_data.txt', 'rt')
#allLines = ControlData.readlines()

#for ln in allLines:
#	if 'PatientCode' not in ln:
#		ln = ln.split('\t')
#		Bed = ln[2]
#		Date = ln[3]
#		Bed = "'%" + Bed + "%'"
#		Date_start = "'" + Date + " 00:00:00'"
#		Date_end = "'" + Date + " 23:59:59.999'"
#		print(Bed, Date_start, Date_end)
#
#ControlData.close()

###########

# open input file and read data
ControlData = open('Control_data.txt', 'rt')
allLines = ControlData.readlines()
ControlData.close()

# open output file
with open('Connexall_SQL_Query.txt', 'wt') as SQL_Query:

	for ln in allLines:
		if 'PatientCode' not in ln:
			ln = ln.split('\t')
			Bed = ln[2]
			Date = ln[3]
			Bed = "'%" + Bed + "%'"
			Date_start = "'" + Date + " 00:00:00'"
			Date_end = "'" + Date + " 23:59:59.999'"
			print('SELECT *', file=SQL_Query)
			print('', file=SQL_Query)
			print('	FROM CONNEXALL_DM_PatientAlarms.dbo.CPACTRPT WITH(NOLOCK)', file=SQL_Query)
			print('			INNER JOIN CONNEXALL_DM_PatientAlarms.dbo.CALLPNT WITH(NOLOCK) on CPACTRPT.CP_ID=CALLPNT.CP_ID', file=SQL_Query)
			print('		WHERE', file=SQL_Query)
			print('', file=SQL_Query)
			print("		TYPE IN ('1032' ,'1034' ,'1035','1036','1441','1470')", file=SQL_Query)
			print("		AND TIME_POSTED between", Date_start, "AND", Date_end, file=SQL_Query)
			print("		AND LABEL like", Bed, file=SQL_Query)
			print("		AND FIXED_INFO like '%Low Perf%'", file=SQL_Query)
			print('', file=SQL_Query)

		
SQL_Query.close()
	