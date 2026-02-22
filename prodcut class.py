class Product:
    
    """
    A Class with the properties of a product
    
    Properties:
              name: str, name of product
              description: str, description of product,=
              price: float, price of product
              weight: int or float, weight of product in grams
    """

    def __init__(self, name, description, price, weight_grams):
        self._name = name
        self._description = description
        self._price = price
        self._weight_grams = weight_grams
        
    @property  
    def name(self):
        """
        A function that gets the name of an instance
        """
        return self._name
    
    @name.setter 
    def name(self, new_value):
        """
        A function that validates the type of data being set if not a string a value error is raised
        """
        if isinstance(new_value,str):
              self._name = new_value
        else:
              raise ValueError("Name must be a string")
        


    @property  
    def description(self):
        return self._description
    
    @description.setter 

    def description(self, new_value):
        if isinstance(new_value,str):
              self._description = new_value
        else:
              raise ValueError("Description must be a string")  


    @property  
    def price(self):
        return self._price
    
    @price.setter # This is a setter method
    def price(self, new_value):
        if isinstance(new_value,float):
              self._price = new_value
        else:
              raise ValueError("Price must be a number")     
        

    @property  
    def weight_grams(self):
        return self._weight_grams
    
    @weight_grams.setter 
    def weight_grams(self, new_value):
        if isinstance(new_value,(int,float)):
              self._weight_grams = new_value
        else:
              raise ValueError("Weight must be a number")     
     
    
    def calculate_shipping(self):
        
        """
        A function that calculates the cost of shipping
        
        Args:
             If the product weighs less than or equal to 1000 grams, the cost is 5
             If the product weighs more than 1000 grams, but less than 5000 grams, the cost is 8
             If the product weighs 5000 grams or more, the cost is 10
             
        return: 
              Float or Int number
              
        raises:
              None
        """
        if self._weight_grams<= 1000:
            print("The cost is £5")
        if self._weight_grams >1000 and self._weight_grams <5000:
                print("The cost is £8")
        if self._weight_grams>= 5000:  
                    print("The cost is £10")
       
    
class Book(Product):
     """
     A Child class called book which extends the parent class

     New Properties:
                    book Number: Int, unique number different books
                    is paper back: boolean, True or False check
     """
     def __init__(self, name, description, price, weight_grams, book_number, is_paperback):
          super().__init__(name, description, price, weight_grams)
          self._book_number = book_number
          self._is_paperback = is_paperback 

     def calculate_shipping(self):
          """
          A Function that calculates cost of shipping

          Args:
              If book is paperback cost if shipping is 3
              If book is Hardback cost of shipping is 4

          return:
                str, States the cost of shipping

          """
          if self._is_paperback:
               print("The Shipping cost is £3")
          else:
               print("The shipping cost is £4")
        


P1 = Product("Moby","blue", 10, 5500)
#P1.calculate_shipping() 
        
B1 = Book("harry potter", "fantasy",20,5000, 97190, False)   
B1.calculate_shipping()     