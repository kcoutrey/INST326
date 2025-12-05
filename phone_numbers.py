from argparse import ArgumentParser
import re
import sys



class PhoneNumber:
    """Class that initializes and validates a US Phone Number. 

    This class should be able to pass in the phone number as a string or 
    integer value with precisely 10 digits. When the phone number is not 10
    digits, a ValueError is raised.
    
    Attributes:
        area_code(str): The three digit area code.
        exchange_code(str): The three digit exchange code.
        line_number(str): The four digit line number.
    """
    LETTER_TO_NUMBER = {
    'A': '2',
    'B': '2',
    'C': '2',
    'D': '3',
    'E': '3',
    'F': '3',
    'G': '4',
    'H': '4',
    'I': '4',
    'J': '5',
    'K': '5',
    'L': '5',
    'M': '6',
    'N': '6',
    'O': '6',
    'P': '7',
    'Q': '7',
    'R': '7',
    'S': '7',
    'T': '8',
    'U': '8',
    'V': '8',
    'W': '9',
    'X': '9',
    'Y': '9',
    'Z': '9'
}
    def __init__(self, num):
        """
        Initlizes a PhoneNumber object by validating the string digit.
        
        The letters are converted to digits with help of a regular expression
        that assists with removing extraneous characters
        
        Args:
            num (str): String object representing the phone number.
            
        Raises:
            ValueError: When the phone number does not have exactly ten digits
            or if an 11 digit number does not begin with a one.
            
        Side Effects:
            Creates the phone number object with area code, exchange code,
            and line number initialized. 
        """
        #Retrieving only numbers/letters 
        digits = re.sub(r'[A-Za-z]', lambda match: 
        self.LETTER_TO_NUMBER[match.group(0).upper()], str(num))
        digits = re.sub(r'\D', '', digits)
        if len(digits) == 11: #COnditional to check length
            if digits[0] != '1':
                raise ValueError("11-digit number must begin with 1")
            digits = digits[1:]  
        elif len(digits) != 10:
            raise ValueError("Phone number must have exactly 10 digits")
        area_code = digits[:3]
        exchange_code = digits[3:6]
        line_number = digits[6:]
        
        #Setting attributes
        self.area_code = area_code
        self.exchange_code = exchange_code
        self.line_number = line_number
        self.isInvalidNumber()
        
        
    def isValidNumbers(self):
        """Converts phone number to integer.
    
         Returns:
        int: The 10-digit phone number as integer value"""
        return int(self.area_code + self.exchange_code + self.line_number)
    
    def isInvalidNumber(self):
        """Creates logic to validate the area and exchange code vlaues
        
        Raises:
            ValueError: The three digit area or exchange code begins with a 
            0 or 1 or ends with an 11.
        """
        #Verifying logic - neither area/exchange code can begin/end with 0,1,11
        if self.area_code[0] in ('0', '1'):
            raise ValueError("Area code cannont begin with 0 or 1")
        if self.area_code.endswith('11'):
            raise ValueError("Area code cannot end with 11")
        if self.exchange_code[0] in ('0', '1'):
            raise ValueError("Exchange code cannont begin with 0 or 1")
        if self.exchange_code.endswith('11'):
            raise ValueError("Exchange code cannot end with 11")
    
    def printAreaCode(self):
        """Gets the area code number
            
        Returns:
                str: The area code
        """
        #returning area code
        return self.area_code
    
    def printExchangeCode(self):
        """Gets the exhange code
        
        Returns:
                str: The exchange code
        """
        #returning exchange code
        return self.exchange_code
    
    def printLineNumber(self):
        """Gets the line number
        
        Returns:
            4 digit line number"""
        #returning area code
        return self.line_number
    
    def __repr__(self):
        """Returns the representation string of the number
        
        Returns:
            str: The given representation string
        """
        #return representation string
        return (f"PhoneNumber('{self.area_code}{self.exchange_code}"
            f"{self.line_number}')")
        
    def __str__(self):
        """Returns the full phone number
        
        Returns:
            str: String in standard phonenumber format (123)-456-7890
        """
        return(f"({self.area_code}) {self.exchange_code}-{self.line_number}")
    
    def __lt__(self, other):
        """Compares two phone number objects with one another"""
        return self.isValidNumbers() < other.isValidNumbers()
    
    
def read_numbers(path):
    """Reads phone numbers from a file and sorts them
    
    Args:
        path (str): Path to a filepath with phone numbers and names
    
    Returns:
        list: List of tuples sorted by the phone number.
    """

    list = []
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if line:
                line_part = line.split('\t')
                if len(line_part) == 2:
                    name = line_part[0]
                    number = line_part[1]
                    obj = PhoneNumber(number)
                    list.append((name, obj))
        return sorted(list, key=lambda x: x[1])
                

def main(path):
    """Read data from path and print results.
    
    Args:
        path (str): path to a text file. Each line in the file should consist of
            a name, a tab character, and a phone number.
    
    Side effects:
        Writes to stdout.
    """
    for name, number in read_numbers(path):
        print(f"{number}\t{name}")
        


def parse_args(arglist):
    """Parse command-line arguments.
    
    Expects one mandatory command-line argument: a path to a text file where
    each line consists of a name, a tab character, and a phone number.
    
    Args:
        arglist (list of str): a list of command-line arguments to parse.
        
    Returns:
        argparse.Namespace: a namespace object with a file attribute whose value
        is a path to a text file as described above.
    """
    parser = ArgumentParser()
    parser.add_argument("file", help="file of names and numbers")
    return parser.parse_args(arglist)

if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    main(args.file)
