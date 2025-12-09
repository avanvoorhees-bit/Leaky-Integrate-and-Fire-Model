import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from my_module.functions import lif_neuron

def test_no_current_no_spikes():
    '''
    sets current to 0 and asserts that number of spikes and firing rate and spike times are all either 0 or empty. 

    Asserts
    -------
    n_spikes ==0:
        no spikes should occur. 
    firing_rate == 0:
        firing rate should be 0
    spike_times == []
        there shouldnt be any spike times recorded. 
    

   '''
    spike_times, n_spikes, firing_rate = lif_neuron(
       
        set_current = 0,
       
        current_on = 0.2,
        
        current_off = 0.7)
        
    assert n_spikes == 0
    assert firing_rate == 0
    assert spike_times == []
        


def test_firing_rate_computation():
    '''
    Test that the firing rate is computed correctly within the function. The firing rate should equal the number of spikes over the duration or time interval of the current stimulation

    Asserts
    -------
    abs(expected - firing_rate) < 1e-6:
        firing rate is correct within a small range. 
    '''
    current_on = 0.2
    
    current_off = 0.7


    spike_times, n_spikes, firing_rate = lif_neuron(
       
        set_current = 8,
       
        current_on = current_on,
        
        current_off = current_off)

    duration = current_off - current_on
    #T2 - T1 = duration. I use this to divide n_spikes, to give us what our expected firing rate should be. 
    
    expected = n_spikes / duration
    # gives us our expected firing rate. 

    assert abs(expected - firing_rate) < 1e-6 
    # instead of say == 0 I used <1e-6 because I'm using floats, so this allows for some error. 


def test_spikes_within_current_window():
    '''
    Tests that all the spikes occur only when current is applied and not at any other point in time.

    Asserts
    -------
    For each t in spike_times:
        current_on <= t <= current_off
        Every spike time must fall inside the stimulating window. 
    '''
    
    current_on = 0.2
    
    current_off = 0.7

    spike_times, n_spikes, firing_rate = lif_neuron(
        
        set_current = 800,
        
        current_on = current_on,
        
        current_off = current_off)
   
    tol = .003
    #tolerance because float. same as above. However for some reason the tolerance needs to be a lot lower for spike timing. I wnet back through the code and I'm not really sure why. 
   
    print("current_on:", current_on, "current_off:", current_off)
    # I wrote this print function printing current on current off, and then the min and max spike times, just so i could see how much variability there was. This was hoonestly suprising. 
    if spike_times:
    #just a clever way to say if there's stuff in this list then...
        
        print("min spike_time:", min(spike_times))
        # prints out the minimum recorded spike time from the list. 
       
        print("max spike_time:", max(spike_times))
        # prints out the max spike time from the list. 

    for t in spike_times:
    # I loop through the list and compare each value to current on and current off, all of these values are in seconds. 
       
        if not (current_on - tol <= t <= current_off + tol):
        # this is if the test fails meaning that spike occured outside the range. 
            
            print("violating spike_time:", repr(t))
            # this just prints that the test failed and what value of t was responsible, or in other words, what momment in time a spike occured that made the test fail. 
           
            assert False  
            # this is my what the frick is going on code... was not expecting an assertion error here. 


def test_both_list_same_length():
    ''' 
    Checks to make sure that voltage list and time list are the same length for plotting.

    Asserts
    -------
    len(voltages_over_time) == len(times)
    '''
    
    current_on = 0.2
    
    current_off = 0.7
    
    set_current = 8
    
    spike_times, n_spikes, firing_rate, times, voltages_over_time = lif_neuron(
        set_current = set_current,
        
        current_on = current_on,
        
        current_off = current_off,
        
        plot = False,
        
        return_traces = True)
   
    print('length voltages:', len(voltages_over_time), '\nlength times:', len(times))
   
    assert len(voltages_over_time) == len(times)
    # i don't know how much explaining this one needs but an important test. 


def test_refactory_duration():
    '''
    Tests to make sure that the refactory mechanism works, and no spikes occur less then 2 ms apart. 

    Asserts
    -------
    n_spikes >= 2
        there are more then 2 spikes
    np.all(intervals >= refactory)
        all of the differences are greater then 2 ms
    '''
    
    refactory = .002 
    # should be 2 ms, thats what it's set to in lif_neuron
    
    spike_times, n_spikes, firing_rate = lif_neuron(
        set_current = 30,
        # pretty high current, so we can really be sure time spacing isnt just due to low current. 
        current_on = 0.1,
        #also set a long time interval for the same reason as above
        current_off = 0.9,
        plot = False,
        return_traces = False)
    
    assert n_spikes >= 2
    # need atleast 2 spikes
   
    intervals = np.diff(spike_times)
    #I need a list to compare the time differences between all the spike times. 

    assert np.all(intervals >= refactory)
    #just checks the whole list and makes sure its all true. that the difference between the spike times is always greater then or equal to 2ms, it should never be less. 


    
        
        
    








    