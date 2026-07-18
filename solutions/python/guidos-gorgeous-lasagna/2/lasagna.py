"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""
EXPECTED_BAKE_TIME = 40

def bake_time_remaining(elapsed_bake_time):
    """Validate function.__doc__ exists for each function.
       Check the attribute dictionary of each listed function
       for the presence of a __doc__ key.

       :return: unexpectedly None error when __doc__ key is missing.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time      
def preparation_time_in_minutes(number_of_layers):
    """Validate function.__doc__ exists for each function.
    Check the attribute dictionary of each listed function
    for the presence of a __doc__ key.

    :return: unexpectedly None error when __doc__ key is missing.
    """
    return number_of_layers * 2
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Validate function.__doc__ exists for each function.
    Check the attribute dictionary of each listed function
    for the presence of a __doc__ key.

    :return: unexpectedly None error when __doc__ key is missing.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    """Calculate the elapsed cooking time.
    
    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
        elapsed_bake_time (int): Time the lasagna has been baking in the oven.
    
    Returns:
        int: The total time elapsed (in minutes) preparing and baking.

    This function takes two integers representing the number of lasagna 
    layers and the time already spent baking the lasagna. It calculates 
    the total elapsed minutes spent cooking (preparing + baking).
    
    """