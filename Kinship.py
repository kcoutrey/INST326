from argparse import ArgumentParser

from pkg_resources import _parents
import family.json
import relationships
import sys.argv

class Person:
    def __init__(self, name, gender):
        """
        Initialize obj Person with a name and gender.
    
        Args:
            name (str): The person's name (a string)
            gender (str): The person's gender ('f', 'm', or 'n')
        """

        self.name = name
        self.gender = gender
        self.parents = []
        self.spouse = None
    
    def add_parent(self, parents):
        """
            Appends parent object to parent list
            
            Args:
                parent: parent instance representing a parent
        """
        super.__init__(parents)
        self.parents.append(parents)
    
    def add_spouse(self, spouse):
        """
            Inititalizes spouse
            
            Args:
                spouse: Instance representing spouse
        """
        self.spouse = spouse
        
    def connections(self):
        """
            Builds dictionary of all relatives apart of persons ancestry.
        """
        
        #Empty dictionary
        cdict = {self: ""}
        queue = [self]
        
        #index to count through queue
        i = 0
        
        while i < len(queue):
            person = queue[i]
            i += 1
            
            personpath = cdict[person]
            
            #Adding parents to the queue
            for parent in person.parents:
                if parent not in cdict:
                    cdict[parent] = personpath + "P"
                    queue.append(parent)
                    
        if ("S" not in personpath and person.spouse is not None and 
            person.spouse not in cdict):
            cdict[person.spouse] = personpath + "S"
            # Adding spouse to queue from person 
            queue.append(person.spouse)

        return cdict
                    
    def relationship_to(self, other_person):
        """
        Determines relationship between Persons.
    
    Args:
        other: Another Person instance
        
    Returns:
        str or None: Kinship term, "distant relative", or None if unrelated
    """
    # Getting connections from connections method
        self_connections = self.connections()
        other_person_connections = other_person.connections()
    
    # Shared relatives object that is set to the keys of the person and self
        shared_relatives = (self_connections.keys() & 
                   other_person_connections.keys())
    
    # Conditional, if no shared relatives than return None
        if not shared_relatives:
            return None
    
    # Empty list shared_values to see if there are shared relatives for each 
        #person
        shared_values = []
        for relative in shared_relatives:
            combined_path = (self_connections[relative] 
                             + other_person_connections[relative])
            shared_values.append(combined_path)
    
    # Using min to find LCR
        lcr = min(shared_values, key=len)
    
    # Conditional to check if theres any correspondance to otherkin
        if lcr in relationships.relationships:
            return relationships.relationships[lcr][self.gender]
        else:
            return "Distant relative"
    
class Family:
    def __init__(self, family_dict):
        """
            Initializes family from dictionary 
            
            Args:
                family_dict: dictionary with keys "individual", "parents", and 
                "couples"
        """
        
        #empty dictionary that stores family
        self.people = {}
        
        #Person instance for both genders in family
        for name in family_dict["individuals"]:
            gender = family_dict["individuals"][name]
            self.people[name] = Person(name, gender)


        #Parent-child logic
        for person_name in family_dict["parents"]:
            #Retrieving family name
            person = self.people[person_name]
            parent_names = family_dict["parents"][person_name]
            #Adding parent
            for parent_name in parent_names:
                parent = self.people[parent_name]
                person.add_parent(parent)
                
        #Setting up the family relationship
        for couple in family_dict["couples"]:
            person1 = self.people[couple[0]]
            person2 = self.people[couple[1]]
            
            #Setting up spouses
            person1.set_spouse(person2)
            person2.set_spouse(person1)
                
    def relation(self, name1, name2):
        """
            Looks up person object representing two people
            
            Args:
                name1: Name of first person
                name2: Name of second person
        
        """
        person1 = self.people[name1]
        person2 = self.people[name2]
            
        return person1.relationship_to(person2)
    
def main(filepath, name1, name2):
    """
        Creates path to JSON file representing the family
        
        Args:
        
    """
    relation(filepath, name1, name2)

def parse_args(argslist):
    """
        Parses command line arguments
        
        Args:
            arglist: Command line aguments
            
        Returns:
            A person object with name1 and name2 instances
    """
    
    
    parser = ArgumentParser()
    
    parser.add_argument("filepath", help="path to JSON file")
    
    parser.add_argument("name1", help="name of the first person")
    
    args = parser.parse_args(argslist)
    return args

if __name__ == "__main__":
    args = parse_args(sys.argv[:1])
    main(args.filepath, args.name1, args.name2)
