import logging
import pymongo
import json
from bson import json_util, ObjectId
import os
from dotenv import load_dotenv

load_dotenv()

class DatabaseManager:
    def __init__(self, db_name):
        self.db_url = os.getenv('DB_HOST_URL')
        self.client = pymongo.MongoClient(self.db_url)
        self.db = self.client[db_name]
    
    def get_collection(self, collection_name):
        return self.db[collection_name]
    
    def get_collection_as_json(self, collection_name, document_id):
        query = {"_id": ObjectId(document_id)}
        collection = self.get_collection(collection_name)
        result = collection.find_one(query)
        return json.loads(json_util.dumps(result))
    
    def update_document(self, collection_name, document_id, new_data):
        try:
            collection = self.get_collection(collection_name)            
            if not isinstance(new_data, dict):
                raise ValueError("new_data should be a dictionary.")
            
            # Convert new_data to BSON format
            bson_data = json_util.loads(json_util.dumps(new_data))
            
            result = collection.replace_one({'_id': ObjectId(document_id)}, bson_data)

            if result.modified_count > 0:
                return f"Document with ID {document_id} updated successfully."
            else:
                logging.info(f"UPDATE DOCUMENT FUNCTION FAILED: {result}")
                return f"Document with ID {document_id} not found or no changes made."
        
        except Exception as e:
            logging.error(f"Error updating document with ID {document_id}: {e}")
            return f"Error updating document with ID {document_id}: {e}"

