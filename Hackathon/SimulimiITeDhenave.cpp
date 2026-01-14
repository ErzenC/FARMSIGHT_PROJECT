void setup() {
  Serial.begin(9600); // Fillimi i komunikimit serial
}

void loop() {
  // Gjenerimi i vlerave të rastësishme për lagështinë dhe temperaturën
  int soilMoistureValue = random(300, 800); // Vlera e rastësishme për lagështinë e tokës
  int tempValue = random(15, 30); // Vlera e rastësishme për temperaturën (në gradë Celsius)
  
  // Dërgimi i të dhënave në portën seriale
  Serial.print(soilMoistureValue);
  Serial.print(",");
  Serial.println(tempValue);
  
  delay(1000); // Leximi çdo sekondë
}
