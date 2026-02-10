import serial
import time
import datetime

# ---- Configure -----
ARDUINO_PORT = 'COM3' # PLEASE ENSURE THIS IS THE PORT THE ARDUINO UNO IS CONNECTED TO
BAUD_RATE = 9600

# Schedule for Monday, Tuesday and Thursday
Schedu_MTT = [
    (7, 10), (7,20), (7, 50), (7, 55), (8, 00), (8, 30), (9, 00), (9, 30), (10, 00), (10, 25), (10, 30), (11, 00), (11, 30), 
    (12, 00), (12,30), (13, 00), (13, 50), (13, 55), (14, 00), (14, 30), (15, 00), (15, 25), (15, 30), (16, 50), (16, 55)
]

# Schedule for Wednesday
Schedu_W = [
    (7, 10), (7, 35), (7, 40), (8, 10), (8, 40), (9, 10), (9, 40), (10, 10), (10, 25), (10, 30), (11, 00), (11, 30), 
    (12, 00), (12,30), (13, 00), (13, 50), (13, 55), (14, 00), (14, 30), (15, 00), (15, 25), (15, 30), (16, 50), (16, 55)
]

# Scehedule for Friday
Schedu_F = [
    (7, 10), (7,20), (7, 50), (7, 55), (8, 00), (8, 30), (9, 00), (9, 30), 
    (10, 00), (10, 25), (10, 30), (11, 00), (11, 30), (12, 00), (12,30), (13, 00)
]

# Test Scehduele
Schedu_Test = [(17, 00)]

def trigger_siren():
    try:
        # Open Connection To Board, Send 'R', Close Connection
        with serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1) as ser:
            time.sleep(2) # Wait for Arduino to reset/initialise
            ser.write(b'R')
            print(f"Command Sent at {datetime.datetime.now()}")
    except Exception as e:
        print(f"Error Connecting To Arduino: {e}")
        
print("--- Siren System Running ---")
print(f"Connected to {ARDUINO_PORT}")

last_minute_checked = -1

while True:
    now = datetime.datetime.now()
    
    # Check if today is a Monday, Tuesday or Thursday (Monday = 0, Tuesday = 1, Thursday = 3)    
    if now.weekday() in (0, 1, 3):
        
        # Check against Monday, Tuesday and Thursday schedule
        if (now.hour, now.minute) in Schedu_MTT:
            
            # Ensures we only ring the siren only once per minute
            if last_minute_checked != now.minute:
                print(f"The Time is {now.strftime('%H:%M:%S')} , sounding siren...")
                trigger_siren()
                last_minute_checked = now.minute
    
     # Check if today is a Wednesday (Wednesday = 2)    
    if now.weekday() == 2:
    
        # Check against Wednesday schedule
        if (now.hour, now.minute) in Schedu_W:
            
             # Ensures we only ring the siren only once per minute
            if last_minute_checked != now.minute:
                print(f"The Time is {now.strftime('%H:%M:%S')} , sounding siren...")
                trigger_siren()
                last_minute_checked = now.minute
        
    # Check if today is a Friday (Friday = 4)    
    if now.weekday() == 4:
    
        # Check against Friday schedule
        if (now.hour, now.minute) in Schedu_F:
            
             # Ensures we only ring the siren only once per minute
            if last_minute_checked != now.minute:
                print(f"The Time is {now.strftime('%H:%M:%S')} , sounding siren...")
                trigger_siren()
                last_minute_checked = now.minute
                
        # ------------- CODE TO TEST THE SIREN ------------ #
 #       elif (now.hour, now.minute) in Schedu_Test:
 #           
 #            # Ensures we only ring the siren only once per minute
 #           if last_minute_checked != now.minute:
 #               print(f"The Time is {now.strftime('%H:%M:%S')} , sounding siren...")
 #               trigger_siren()
 #               last_minute_checked = now.minute

    time.sleep(1)  # Check every second
