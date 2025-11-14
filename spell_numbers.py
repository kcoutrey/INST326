"""Convert numbers from digits to words in _____."""


from argparse import ArgumentParser
import sys


LANGUAGES = ["est"]
ones = ["", "üks", "kaks", "kolm", "neli", "viis", "kuus", "seitse", "kaheksa",
        "üheksa"]
teens = ["kümme", "üksteist", "kaksteist", "kolmteist", "neliteist", "viisteist", 
         "kuusteist", "seitseteist", "kaheksateist", "üheksateist"]
tens = ["", "", "kakskümmend", "kolmkümmend", "nelikümmend", "viiskümmend", 
        "kuuskümmend", "seitsekümmend", "kaheksakümmend", "üheksakümmend"]
hundred = "sada"
thousand = "tuhat"


def one_digit(n):
    """
    Returns one estonian digit 0-9.
    
    Args:
        n (int): Single digit number
    
    Returns:
        str: Estonian word for digit
    """
    return ones[n]

def teen_digits(n):
    """
    Returns estonian numbers from 10-19.
    
    Args:
        n (int): Number from 10-19
    
    Returns:
        str: Estonian word for digit
    """
    return teens[n - 10]

def two_digit(n):
    """
    Returns two-digit estonian number.
    
    Args:
        n (int): Two-digit number
    
    Returns:
        str: Estonian word for digit
    """
    if n < 10:
        return one_digit(n)
    elif n < 20:
        return teen_digits(n)
    else:
        tens_div = n // 10
        ones_dig = n % 10
        words = [tens[tens_div]]
        if ones_dig > 0:
            words.append(one_digit(ones_dig))
        return " ".join(words)

def three_digit(n):
    """
    Returns three-digit estonian number.
    
    Args:
        n (int): Three-digit number
    
    Returns:
        str: Estonian words for the number
    """
    if n < 100:
        return two_digit(n)
    hundreds_digit = n // 100
    remainder = n % 100
    words = []
    # conditional for hundreds
    if hundreds_digit == 1:
        words.append(hundred)
    else:
        words.append(one_digit(hundreds_digit) + hundred)    
    #remainder word for hundreds ten and one digits
    if remainder > 0:
        words.append(two_digit(remainder))
    return " ".join(words)

def est(number):
    """
    Return an estonian number with no leading trailspace.
    
    Args:
        number (int): Integer between 0 and 999,999
    
    Returns:
        str: Estonian word representation with no leading trailspace
    """
    #returning 0 if number is zero
    if number == 0:
        return "null"
    words = []  
    thousands_parse = number // 1000
    remainder = number % 1000
    #handling and getting word for thousands
    if thousands_parse > 0:
        if thousands_parse == 1:
            words.append(thousand)
        else:
            words.append(three_digit(thousands_parse) + " " + thousand)
    #remainder digit
    if remainder > 0:
        words.append(three_digit(remainder))
    return " ".join(words).strip()

def main(language_code, input_file_path, output_file_path):
    """
    Writes the language code (estonian) into numbers_text.
    
    Args:
        language_code (str): a three-letter ISO 639-3 language code
        input_file_path (str): the path to an input file containing one 
        number per line
        output_file_path (str): the path to an output file that you will create
    
    Raises:
        ValueError: If language_code is anything other than "est"
    """
    if language_code != "est":
        raise ValueError("The supported languages are: EST.")
    input_file = open(input_file_path, 'r', encoding='utf-8')
    try:
        output_file = open(output_file_path, 'w', encoding='utf-8')
        try:
            while True:
                current_line = input_file.readline()
                if current_line == '':
                    break
                trimmed_line = current_line.strip()
                if trimmed_line != '':
                    as_integer = int(trimmed_line)
                    result_text = est(as_integer)
                    to_write = "{} = {}\n".format(as_integer, result_text)
                    output_file.write(to_write)
        finally:
            output_file.close()
    finally:
        input_file.close()




def parse_args(arglist):
    """Parse command-line arguments.
    
    Three arguments are required, in the following order:
    
        lang (str): the ISO 639-3 language code of the language the user wants
            to convert numbers into.
        input_file (str): path to a file containing numbers expressed as digits.
        output_file (str): path to a file where numbers will be written as words
            in the target language.

    Args:
        arglist (list of str): list of command-line arguments.

    Returns:
        namespace: the parsed arguments as a namespace. The following attributes
        will be defined: lang, input_file, and output_file. See above for
        details.
    """
    parser = ArgumentParser()
    parser.add_argument("lang", help="ISO 639-3 language code")
    parser.add_argument("input_file", help="input file containing numbers")
    parser.add_argument("output_file", help="file where output will be stored")
    return parser.parse_args(arglist)


if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    main(args.lang, args.input_file, args.output_file)
