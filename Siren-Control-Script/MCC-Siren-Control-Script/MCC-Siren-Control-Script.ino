//-----------Siren System by some IT Guys--------------------------//
//------------------COPYRIGHT 2026-------------------------------------//

const int relayPin = 7; //Relay Pin

void setup() {
  Serial.begin(9600);       // Listen for commands from PC
  digitalWrite(relayPin, HIGH); // Start with Siren OFF
  pinMode(relayPin, OUTPUT);  
}

void loop() {
  // Check if the PC sent any data
  if (Serial.available() > 0) {
    char command = Serial.read();

    // If PC sends 'R' (Ring), fire the relay
    if (command == 'R') {
      digitalWrite(relayPin, LOW);  // Turn ON
      delay(4000);                  // Wait 4 seconds
      digitalWrite(relayPin, HIGH); // Turn OFF
    }
  }
}
