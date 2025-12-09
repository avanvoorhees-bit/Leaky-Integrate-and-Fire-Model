import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


def lif_neuron(set_current, current_on = .2, current_off = .7, plot = False, return_traces = False):
    '''
    Simulates a single Leaky integrate and fire neuron given a time interval and current magnitude. 

    Parameters
    ----------
    set_current : float
        Input current amplitude (arbitrary units
    current_on : float
        Time in seconds when current turns on. 
    current_off: float
        time in seconds when current turns off. 
    plot : bool
        If True, produces a plot of voltage vs time

    Returns
    -------
    spike_times : list of float
        Times when spikes occured
    n_spikes : int
        Total number of spikes. 
    firing_rate : float
        Firing rate in spikes per second during the stimulating window. 
    '''
    
    T = 0.0 
    # heres what we'll add dt to each time we step through time. 
    
    dt = 0.00005 
    # this is the time step, so each loop is .05 milliseconds. so that means .05 milliseconds of activity is represented for each time point. 
    
    V_threshold = -50 
    # this is the threshold for a spike
    
    V0 = -65 
    # heres essentially the target for decay, our resting voltage. 

    V = -60 
    # doesnt matter this value just our inital voltage - will decay to -65 anyhow. 
    
    R = 1 
    # this is resistance
    
    I_t = 0 
    # this is our current which will be updated. 
    
    Cm = 200e-12 
    # 200 pF our capacitance really not relevant because im using a.u., other than to calculate tau
    
    Rm = 100e6 
    # membrane resistance. again not relelvant other than for tau. 
   
    tau = Cm * Rm 
    # 20ms time it takes for 2/3 of decay to happen. This is what controls how fast our leak occurs at, or the strength of the leak back to resting voltage. Honestly I could've just set tau to .02 but this gives you a way to change capacitance if you need to, idk... 
    
    current_on = current_on 
    # this is the begining of our time current interval. when do you start stimulating your neuron. 
    
    current_off = current_off 
    # tells you when you have to stop current. 
    
    set_current = set_current * 1000 
    # what you want to set your magnitude of current to, but I multiplied by 1000 for scaling factor. 
    
    voltages_over_time = [] 
    #heres what we append our voltages to each time step. 
    
    n_spikes = 0 
    # heres what we use to count the number of spikes, essentially when we reach threshold, we just add one to this value. 
    
    refactory_counter = 0 
    # for refactory period, so we can both set this to a certain value and subtract from it in an if loop, to establish a certain voltage for a certain ammount of time after a spike. 
    
    spike_times = [] 
    # to record spike times 
    
    V_reset = -70 
    # this is what we set our voltage to during the refactory period, its honestly mostly for visual signifigance in the voltage plots. 
    
    times = [] 
    # this is our x axis for our plot. so every data point for voltage has a corresponding data point for time. 
    
    currents = [] 
    #didn't use this list at all. Could've included another y value in plot for current which would've been cool. but for another time.   
    
    while 0 <= T < 1: 
    #our while loops gives our range of simulation time. essentially while were still in our time window, we'll loop through each time step, computing our new voltage using Eulors method and determing weather there is a current or not. 
        
        if current_on <= T <= current_off: 
        # this is how we activate our current during simulation taking magnitude and our on off interval. 
            
            I_t = set_current
            # during this conditonal we want our current that gets fed through our equation, to be equal to the set current. 
        else:
           
            I_t = 0
        
        if refactory_counter > 0: 
        # holds our voltage at our reset voltage during refactory period so that spikes dont happen immedietly after each other. When we record a spike, we also set this counter = to our refactory_steps, which is refactory period divided by dt, so that if you in theory wanted to change dt, the refactory period would still be 2ms(I did change dt a lot lol) each loop through this condition subtracts from the refactory counter, and the division I explained earlier makes it so it takes 2ms amount of time steps for it to equal 0 and exit the refactory period.  
           
            V = V_reset
           
            refactory_counter -= 1
        
        else:
           
            leak =  - (V - V0) / tau 
            # this else function is when were not spiking. this gives us our decay rate essentially the left side of equation
           
            drive = I_t * R 
            # this is how our current influences our equation. our drive essentially. 
           
            dVdt = (leak + drive) 
            # this is our slope of the differential equation. 
            
            dV = dVdt * dt 
            # this is eulors method to give us our change in voltage for a given time step.

            refactory_period = .002 
            # 2 ms
            
            refactory_steps = int(refactory_period / dt) 
            # I changed dt to be smaller then 1ms so I needed a way to update refactory period to last 2 ms not 200 ms. so if refactory counter is equal to refactory steps and refactory steps is just the desired period divided by dt then we should have 2 ms with respects to the time steps.

            if V >= V_threshold: 
            # this is our if loop to count spikes and initiate our refactory period and reset voltage. 
                
                spike_times.append(T) 
                # record spike times
               
                n_spikes += 1 
                # this is just adding one to n_spikes each time we reach threshold. This is an important value the function returns for the downstream function. 
               
                V = V_reset
                # This is so for the next time step our voltage is -70, and it should stay there because of the refactory if loop. 
                
                refactory_counter = refactory_steps 
                # this initiates the refactory condition, so the next time step, it will loop through that conditional where refactory counter > 0 
        
        V += dV 
        # this updates our voltage for our given time step - were still in the while loop here. 
        
        T += dt 
        # this essentially allows the whole function to step through time. 
        
        voltages_over_time.append(V) 
        # We want to store voltages over time so we can plot voltages over time haha.  
        
        times.append(T) 
        # this gives a list of time points to correspond with voltages for when we make a data frame - so we can plot voltage over time lol. 
        
        currents.append(I_t) 
        # this gives a list of current if I wanted to add that to the voltage plot (I didnt end up doing this but would be a good idea if I wanted to come back to it)  
   
    if plot == True:
    # here's our plot if statment, It's important we can toggle this plot off, for the downstream function that simulates this many times over. If you're more concerned with the F plot in that downstream function, then the voltage trace is pointless, and just uses compute. 
        

         
        plt.figure(figsize = (20,10))
        plt.plot(times, voltages_over_time, color = 'blue', linewidth = 1)
        plt.xlabel('Time (s)')
        plt.ylabel('Membrane Voltage (mV)')
        plt.title('Leaky Integrate and Fire Neuron Simulation')
        plt.axhline(-50, color = 'red', linestyle = '-.', label = 'Threshold')
        plt.xlim(0, 1)
        plt.ylim(-80, -40)
        plt.legend()
        plt.show()
        
    
    firing_rate = n_spikes / (current_off - current_on) 
    # just number of spikes that occurs during stimulation interval.  

    if return_traces == True:
        return spike_times, n_spikes, firing_rate, times, voltages_over_time
        # I needed a way to return certain traces for my tests, but not return them during normal function operation. 
    
    return spike_times, n_spikes, firing_rate 
    #everything the function actually returns. 

    
    





def run_lif_neuron(start = 1, stop = 10, step = 1, current_on = 0.2, current_off = 0.7, plot = True):
    '''
    Runs the LIF neuron function for a range of inputs of currents and then plots our F curve. 

    Parameters
    ----------
    start : float 
        the first value for current that you want to run. 
    stop: float
        the last value for current that you want to run. 
    step: float
        the step size between the current values, so how many simulations you want to run between the two values. 
    current_on: float
        the begining of our current time interval. 
    current_off: float
        the end of our current time interval. 
    plot : bool
        if this is true then the voltage plot will generate for each loop through the simulations. 
    Returns
    -------
    df : pandas.DataFrame
        DataFrame with columns ['current, 'n_spikes', 'firing_rate'].
    '''
    
    results = [] 
    # here will store our dictionary of the data were extracting for each run of lif model. 
    
    currents = np.arange(start, stop, step) 
    # this initializes what range of currents we want to run in our simulation. 
    
    for i in currents: 
    # here we're looping through each current value in our range, and assigning spike times number of spikes and firing rate to the output of each lif simulation, using a different current each time. 
        
        spike_times, n_spikes, firing_rate = lif_neuron(set_current = i, current_on = current_on, current_off = current_off, plot = plot) 
        # will give me these variables from my simulation for each current.
        
        results.append({'current': i, 'n_spikes' : n_spikes, 'firing_rate': firing_rate}) 
        # then here we append what we assigned above to the dictionary and continue through the loop. 
    
    df = pd.DataFrame(results)
    # when we assign our data frame to df, we can use that variable to plot, and easily return the data frame as well. 
   
    plt.figure(figsize = (8, 5))
    plt.plot(df['current'], df['firing_rate'], marker = 'o', linewidth = 2)
    plt.xlabel('Input Current (a.u.)')
    plt.ylabel('Firing Rate (Hz)')
    plt.title('F-I Curve for LIF Neuron Sim')
    plt.grid(True)
    plt.show()

    return df
    # so pretty much we just return the F plot and the data frame. 



        
        

    
            
    
            


            
        
    
              
    





                 