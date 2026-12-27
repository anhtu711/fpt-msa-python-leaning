def add_two(a,b):
    added = a + b
    return added

def computepay(hours, rate):
    total = 0
    if hours <= 40:
        total = hours * rate
    else:
        total = (40 * rate) + ((hours - 40) * rate * 1.5)
    return total

def compute_grade(score):
    score = 0.0
    try:
        score = float(input('Input score from 0.0 to 1.0'))
        if score > 1.0:
            print('Score must more than 1.0')
        elif score < 0.0:
            print('Score must less than 1.0')
        elif score >= 0.9:
            print('A')
        elif score >= 0.8:
            print('B')
        elif score >= 0.7:
            print('C')
        elif score >= 0.6:
            print('D')
        else:
            print('F below')
    except:  # noqa: E722
        print('Wrong format')