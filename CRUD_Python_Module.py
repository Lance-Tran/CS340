# CRUD_Python_Module.py - Data Access Layer for Grazioso Salvare Animal Shelter

import os
from urllib.parse import quote_plus
from pymongo import ASCENDING, MongoClient
from dotenv import load_dotenv

# Load environment variables from local .env file if present
load_dotenv()


class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    # Whitelisted filter fields and comparison operators to prevent NoSQL operator injection
    ALLOWED_FIELDS = {
        "animal_id",
        "animal_type",
        "breed",
        "color",
        "name",
        "outcome_type",
        "outcome_subtype",
        "sex_upon_outcome",
        "age_upon_outcome_in_weeks",
        "rec_num"
    }
    ALLOWED_OPERATORS = {"$in", "$gte", "$lte", "$gt", "$lt", "$eq"}

    def __init__(self, username=None, password=None):
        # Load connection settings from environment variables with optional overrides
        db_user = username or os.getenv("MONGO_USER")
        db_pass = password or os.getenv("MONGO_PASS")
        db_host = os.getenv("MONGO_HOST", "localhost")
        db_port = os.getenv("MONGO_PORT", "27017")
        db_name = os.getenv("MONGO_DB", "aac")
        db_col = os.getenv("MONGO_COL", "animals")
        auth_source = os.getenv("MONGO_AUTH_SOURCE", db_name)

        if not db_user or not db_pass:
            raise ValueError(
                "Missing MongoDB credentials. Set MONGO_USER and MONGO_PASS in your environment or .env file."
            )

        # URL-encode credentials so special characters do not break the connection URI
        encoded_user = quote_plus(db_user)
        encoded_pass = quote_plus(db_pass)
        uri = f"mongodb://{encoded_user}:{encoded_pass}@{db_host}:{db_port}/?authSource={auth_source}"

        # Initialize Connection
        self.client = MongoClient(uri)
        self.database = self.client[db_name]
        self.collection = self.database[db_col]

    def create_indexes(self):
        """ Provision idempotent single-field and compound indexes for rescue filter predicates """
        try:
            # Compound ESR (Equality -> In -> Range) index supporting RESCUE_FILTERS queries
            self.collection.create_index(
                [
                    ("animal_type", ASCENDING),
                    ("sex_upon_outcome", ASCENDING),
                    ("breed", ASCENDING),
                    ("age_upon_outcome_in_weeks", ASCENDING),
                ],
                name="idx_rescue_filter_compound",
            )
            # Single-field index for direct animal record lookups
            self.collection.create_index(
                [("animal_id", ASCENDING)],
                name="idx_animal_id",
            )
            return True
        except Exception as e:
            print(f"An error occurred while creating indexes: {e}")
            return False

    def _sanitize_query(self, search_criteria):
        """ Validate query keys and operators against whitelists to prevent operator injection """
        if not isinstance(search_criteria, dict):
            raise ValueError("Search criteria must be provided as a dictionary.")

        sanitized = {}
        for field, condition in search_criteria.items():
            if field not in self.ALLOWED_FIELDS:
                raise ValueError(f"Unsupported or disallowed query field: '{field}'")

            if isinstance(condition, dict):
                clean_ops = {}
                for op, val in condition.items():
                    if op not in self.ALLOWED_OPERATORS:
                        raise ValueError(f"Disallowed query operator: '{op}'")
                    clean_ops[op] = val
                sanitized[field] = clean_ops
            else:
                sanitized[field] = condition

        return sanitized

    # Complete this create method to implement the C in CRUD.
    def create(self, data):
        if data is None or not isinstance(data, dict) or not data:
            raise ValueError("Data parameter must be a non-empty dictionary.")

        try:
            self.collection.insert_one(data)
            return True
        except Exception as e:
            print(f"An error occurred during insertion: {e}")
            return False

    # Create method to implement the R in CRUD with server-side projection and bounded reads.
    def read(self, search_criteria=None, projection=None, limit=100):
        if search_criteria is None:
            search_criteria = {}

        # Default server-side projection strips unserializable ObjectId '_id' at the database layer
        if projection is None:
            projection = {"_id": 0}

        try:
            safe_query = self._sanitize_query(search_criteria)
            cursor = self.collection.find(safe_query, projection)
            if isinstance(limit, int) and limit > 0:
                cursor = cursor.limit(limit)
            return list(cursor)
        except Exception as e:
            print(f"An error occurred during read: {e}")
            return []

    # Delete method to implement the D in CRUD
    def delete(self, search_criteria=None):
        if search_criteria is None or search_criteria == {}:
            raise Exception("For safety, an explicit search criteria must be provided.")

        try:
            safe_query = self._sanitize_query(search_criteria)
            result = self.collection.delete_many(safe_query)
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
            safe_query = self._sanitize_query(search_criteria)
            # Uses the MongoDB driver update_many API call as required by the rubric
            result = self.collection.update_many(safe_query, {"$set": update_data})
            # Returns the integer count of objects modified in the collection
            return result.modified_count

        except Exception as e:
            print(f"An error occurred during update: {e}")
            return 0