#Skriver bara ut själva felet, inte sammanhanget runt om.

first_error = None
first_critical = None

loggfil = [
    ("[2025-10-28 09:15:04]", "INFO - System startar..."),
    ("[2025-10-28 09:15:05]", "INFO - Laddar konfiguration"),
    ("[2025-10-28 09:15:06]", "WARNING - Svarstid längre än förväntat (2.1s)"),
    ("[2025-10-28 09:15:07]", "INFO - Initierar databaskoppling"),
    ("[2025-10-28 09:15:08]", "ERROR - Kunde inte ansluta till databas"),
    ("[2025-10-28 09:15:09]", "INFO - Försöker igen..."),
    ("[2025-10-28 09:15:11]", "ERROR - Andra försöket misslyckades"),
    ("[2025-10-28 09:15:12]", "CRITICAL - Systemet stoppades pga. upprepade fel"),
    ("[2025-10-28 09:15:13]", "INFO - Avslutar processer"),
]

for i, (time, message) in enumerate(loggfil):
    if "CRITICAL" in message:
        first_critical = (i, time, message)
        break
    elif "ERROR" in message and first_error == None:
        first_error = (i, time, message)

if not first_critical == None:
    i, time, message = first_critical
    print(f"{i}: Fel: {time}, {message}")
elif not first_error == None:
    i, time, message = first_error
    print(f"{i}: Fel: {time}, {message}")
else: 
    print("Inga fel hittades")