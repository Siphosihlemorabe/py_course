# Read calculator.txt to understand concepts taught
def basic_calc(num1,num2):
    #TODO document what this code does inside the docstring. include the param datatype
    # TODO fix this code so that it works hint learn what is eval()
    """
    Docstring for basic_calc
    parameters:
    returns:

    """
    operation=input("input an operation e.g +-*/")
    result=num1+operation+num2
    return eval(result)
def numbers_and_letters():
    # TODO add a doc string for this
    # TODO return a number represantation of HELLO WORld and add 10
    #  to the number then return result as a word

    # HINT Use ord and chr
    """
   Did you know python treats letters and numbers the same
   well almost 
   in this function we are going to learn how numbers and letters have a relationship


    """
    pass
def float_inacuracy():
    # TODO learn what you can use that is more accurate than float
    '''
    did you know float as a data type are not the most accurate 
    dont believe me then answer this 
    what is 0.1 + 0.2=
    
    '''
    # this will either return true if the ans is 0.3 false if not
    result= 0.1+0.2 == 0.

def calc_floats(num1,num2):
    """
    Docstring for calc_floats
    divide num 1 with num2 and round the number to the 4 decimal places
    
    """
    pass

def stats_for_py(lst:list[int]):
    #TODO calculate the median, mean and mode given a list. you might need to lean the statistic module
    # return median,mode and mean tn this order median,mode, mean
    import statistics
    """
    Docstring for stats_for_py
    
    :param lst: Description
    :type lst: list[int]
    """
def pi():
    #TODO return PI rounded to 5 decimal places
    # use a module dont hardcode this please
    pass



