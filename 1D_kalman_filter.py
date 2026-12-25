# 1D Kalman filter: guess a moving point's position from noisy readings
import random
import matplotlib.pyplot as plt

random.seed(1)            #for getting same plot on every run 

steps=50
speed=1.0     #teh point moves 1 unit per step
noise=4.0     # how wrong teh sensor usally is
move_variance=0.1   #how unsure we are about teh movement

true_position=0.0     #intial position of the point in 1d
estimate=0.0         #our first guess  
variance=100.0     #very unsure at the start

truth, readings, estimates=[],[],[]

for step in range(steps):      #it will run from 0 to 49
    #the point moves, and the reads it with noise
    true_position+=speed
    reading=true_position + random.gauss(0,noise)

    #1. predict: where should point be now?
    prediction= estimate + speed
    prediction_variance=variance+move_variance

    #2.Update:  correct the pridiction using reading
    K=prediction_variance /(prediction_variance + noise **2)
    estimate= prediction +K*(reading - prediction)
    variance=(1-K)*prediction_variance


    truth.append(true_position)
    readings.append(reading)
    estimates.append(estimate)

def average_error(values):
    return sum(abs(v-t) for v,t in zip(values,truth))/len(truth)


plt.plot(truth,label="True position")
plt.plot(readings,"v",label="Noisy readings")
plt.plot(estimates,label="Kalman estimates")
plt.xlabel("STEP")
plt.ylabel("POSITON")
plt.title("1D kalman filter")
plt.legend()
plt.grid()
plt.savefig("kalman_plot.png")
plt.show()

