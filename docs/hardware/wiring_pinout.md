# Diagram Wiring dan Pinout (AMR-Tresia)

| Subsistem | Pin Mikrokontroler | Fungsi | Keterangan |
| :--- | :--- | :--- | :--- |
| Motor Kiri PWM | `TIM1_CH1` (PA8) | Sinyal PWM driver motor | Batas aman ±80% duty cycle |
| Motor Kanan PWM | `TIM1_CH2` (PA9) | Sinyal PWM driver motor | Batas aman ±80% duty cycle |
| Encoder Kiri | `TIM2_CH1/CH2` | Pembacaan kecepatan roda | Quadrature 1024 PPR |
| Encoder Kanan | `TIM3_CH1/CH2` | Pembacaan kecepatan roda | Quadrature 1024 PPR |
| Emergency Stop | `PB12` (EXTI) | Pemutus daya aktuator | Active-low, hardware interrupt |
