# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username=None, password=None):
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        if username and password:
            self.client = MongoClient(f'mongodb://{username}:{password}@localhost:27017/?authSource=aac')
        else:
            self.client = MongoClient('mongodb://aacuser:MyDBpassword2026!@localhost:27017/?authSource=aac')
        # 
        # Initialize Connection 
        # 
        self.database = self.client['aac']
        self.collection = self.database['animals']

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD.
    def create(self, data):
        if data is not None:
            try:
                self.collection.insert_one(data) # data should be dictionary
                return True
            except Exception as e:
                print(f"An error occurred during insertion: {e}")
                return False
        else:
            raise Exception("Nothing to save, because data parameter is empty")

    # Create method to implement the R in CRUD.
    def read(self, search_criteria=None):
        if search_criteria is None:
            search_criteria = {}
            
        try:
            cursor = self.collection.find(search_criteria)
            return list(cursor)
        except Exception as e:
            print(f"An error occurred: {e}")
            return []
     
    # Delete method to implement the D in CRUD
    def delete(self, search_criteria=None):
        if search_criteria is None or search_criteria == {}:
            raise Exception("For safety, an explicit search criteria must be provided.")
            
        try:
            result = self.collection.delete_many(search_criteria)
            # Returns a dictionary showing how many documents were removed
            return {"delete_successful": True, "records_removed": result.deleted_count}
            
        except Exception as e:
            print(f"An error occurred during deletion: {e}")
            return {"delete_successful": False, "records_removed": 0}
        
        # Update method to implement the U in CRUD
    def update(self, search_criteria, update_data):
        if search_criteria is None or search_criteria == {}:
            raise Exception("For safety, an explicit search criteria must be provided.")
        if update_data is None or update_data == {}:
            raise Exception("Update data package cannot be empty.")
            
        try:
            # Uses the MongoDB driver update_many API call as required by the rubric
            result = self.collection.update_many(search_criteria, {"$set": update_data})
            # Returns the integer count of objects modified in the collection
            return result.modified_count
            
        except Exception as e:
            print(f"An error occurred during update: {e}")
            return 0