try :
    f_count = {}
    THRESHOLD = 3
    alerts = []
    with open("logs.txt","r") as file :
        for line in file :
            parts = line.split()
            if len(parts) != 4 :
                continue
            if not parts[2].startswith("user="):
                continue
            username = parts[2].split("=")[1]
            if not username :
                continue
            if not parts[3].startswith("status="):
                continue
            status = parts[3].split("=")[1]
            if status not in ["failed","success"] :
                continue
            if status == "failed" :
                f_count[username] = f_count.get(username,0) + 1
        for user,count in f_count.items() :
            if count >= THRESHOLD:
                if count >= 10 :
                    severity = "CRITICAL"
                elif count >= 5:
                    severity = "HIGH"
                else :
                    severity = "MEDIUM"

                alert = {
                    "username": user,
                    "failed_attempts": count,
                    "severity": severity,
                    "message": "Repeated failed login attempts detected"
                }
                for key,value in alert.items() :
                    print(f"{key} : {value}")
                alerts.append(alert)
        print("\nAll generated alerts:")
        for alert in alerts:
            print(f"{alert['username']} - {alert['failed_attempts']} failed attempts")
        print(f"\nTotal alerts generated: {len(alerts)}")
except FileNotFoundError :
    print("Log file not found!")
