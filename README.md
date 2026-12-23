# ECG-physics-gan
Physics informed GAN for synthetic ECG signals

Does adding physiological equations to a GAN make synthetic ECG more realistic than equations alone or a plain GAN?

### Firt Step
Create a clean synthetic ECG made from simple equations
How it works: each heartbeat is the sum of five Gaussian waves (P, Q, R, S, T), and the beat repeats using the modulo trick, so every beat has the same shape.
Result: 6 beats at 60 BPM.

<img width="1568" height="491" alt="image" src="https://github.com/user-attachments/assets/e84785cf-2d24-4b5b-89fc-46c3b10018bc" />

Next steps is to add realistic noise.
