from config import config
from flask import Flask
from src.req_object import CategoryReqObject, SubcategoryReqObject, ProductReqObject
from src.cloudinary_object import CloudinaryConfig
from src.mongo_utils import DatabaseManager
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


# Create the Flask application
app = Flask(__name__)
app.config.from_object(config['development'])


@app.route('/')
def index():
    return "<h1>Welcome!</h1>"

@app.route('/image_upload/category', methods=['POST'])
def category_route():
    cloudinary_config = CloudinaryConfig()
    db_manager = DatabaseManager(db_name="kioscos-production")
    req_object = CategoryReqObject(cloudinary_config, db_manager)
    return req_object.post()

@app.route('/image_upload/subcategory', methods=['POST'])
def subcategory_route():
    cloudinary_config = CloudinaryConfig()
    db_manager = DatabaseManager(db_name="kioscos-production")
    req_object = SubcategoryReqObject(cloudinary_config, db_manager)
    return req_object.post()

@app.route('/image_upload/product', methods=['POST'])
def product_route():
    cloudinary_config = CloudinaryConfig()
    db_manager = DatabaseManager(db_name="kioscos-production")
    req_object = ProductReqObject(cloudinary_config, db_manager)
    return req_object.post()

# Entry point of the application
if __name__ == '__main__':
    app.run(port=5004)
