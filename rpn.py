from argparse import ArgumentParser
import sys
import rpn


def evaluate(expr):
    """Reduce and evaluate a postfix expression into a single float.
    
    Args:
        expr (str): A string containing separated by spaces containing the 
        postfix expression.
    
    Returns:
        float: The evaluated the postfix expression.
    """
    tokens = expr.strip().split()
    stack = []
    for token in tokens:
        if token in {'+', '-', '*', '/'}: #dictionary of operands
            if len(stack) < 2:
                raise ValueError("Too little operands")
            if len(stack) != 1:
                raise ValueError("Too many operands")
            a = stack[-2] #first operand
            b = stack[-1] #second operand
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                result = a / b
            stack.append(result)
            
            return stack[-1] #returning float
    
def main(filepath):
    """Read a postfix expression from an evaluated file
    
    Args: 
        filename(str): The file with the postfix expression
    """
    try:
        with open(filepath, 'r') as file: 
            for line in file:
                expr = line.strip() #iterating over lines
                if expr:  
                    result = evaluate(expr) #checking if expr isn't empty
                    print(f"{expr} = {result}")
    except FileNotFoundError: #call filenotfound error if file can't be found
        print(f"File not found: {filepath}")


def parse_args(arglist):
    """ Process command line arguments.
    
    Expect one mandatory argument (a file containing postfix expressions).
    
    Args:
        arglist (list of str): arguments from the command line.
    
    Returns:
        namespace: the parsed arguments, as a namespace.
    """
    parser = ArgumentParser()
    parser.add_argument("file", help="file containing reverse polish notation")
    args = parser.parse_args(arglist)
    return args


if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    main(args.file)

