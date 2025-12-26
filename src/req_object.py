import json
from flask_restful import Resource, reqparse
from src.data_processing import change_categ_image, change_subcateg_image, change_product_image

class ReqObject(Resource):
    def __init__(self, cloudinary_config, db_manager):
        """
        Initialize the ReqObject with Cloudinary config and database manager.
        
        :param cloudinary_config: Cloudinary configuration object.
        :param db_manager: Database manager object.
        """
        self.cloudinary_config = cloudinary_config
        self.db_manager = db_manager
        
        self.post_args = self.create_post_args()

    @staticmethod
    def create_post_args():
        """
        Create and configure the request arguments parser.
        
        :return: Configured request parser.
        """
        parser = reqparse.RequestParser()
        parser.add_argument("sucursal_id", type=str, help="Sucursal ID not provided", required=True)
        parser.add_argument("image_path", type=str, help="Image Base64 not provided", required=True)
        parser.add_argument("folder", type=str, help="Folder not provided", required=True)
        parser.add_argument("image_name", type=str, help="Image Name not provided", required=False)
        return parser

    def upload_image(self, image_path, folder, image_name):
        """
        Upload image to Cloudinary.
        
        :param folder: Folder to upload the image to.
        :param image_name: Name of the image to be uploaded.
        :return: Result of the upload operation.
        """
        try:
            result = self.cloudinary_config.upload_image(
                image_path=image_path, 
                folder=folder, 
                public_id=image_name
            )
            return result
        except Exception as e:
            raise RuntimeError(f"Error uploading image: {e}")

    def get_collection(self, sucursal_id):
        """
        Get collection data from the database.
        
        :param sucursal_id: Sucursal ID for the database query.
        :return: JSON representation of the collection data.
        """
        try:
            return self.db_manager.get_collection_as_json("sucursales", sucursal_id)
        except Exception as e:
            raise RuntimeError(f"Error fetching collection data: {e}")

    def update_data_menu(self, document_id, new_data):
        """
        Update the document in the database with new data.
        
        :param document_id: ID of the document to update.
        :param new_data: The new data to update the document with.
        :return: None
        """
        try:
            result = self.db_manager.update_document('sucursales', document_id, new_data)
            print(result)
        except Exception as e:
            raise RuntimeError(f"Error updating document: {e}")

    def update_image(self, document_data, **kwargs):
        """
        Update the image URL in the document data.
        This method should be implemented in derived classes.
        
        :param document_data: The document data containing the menu.
        :param kwargs: Additional parameters needed for updating the image.
        :return: Updated document data.
        """
        raise NotImplementedError("This method should be implemented in derived classes")

    def post(self):
        """
        Handle POST request to upload an image and update the database.
        """
        args = self.post_args.parse_args()
        
        try:
            # Upload the image to Cloudinary
            upload_result = self.upload_image(
                args['image_path'], 
                args['folder'], 
                args.get('image_name')
            )

            # Fetch the current document data
            document_data = self.get_collection(args['sucursal_id'])
            
            # Update the image with the new image URL
            new_data = self.update_image(
                document_data, 
                upload_result['url'],
                **args
            )
            
            # Update the database with the new data
            self.update_data_menu(args['sucursal_id'], new_data)
            
            return {
                "upload_result": upload_result, 
                "document_data": document_data, 
                "new_data": new_data
            }, 200
        except RuntimeError as e:
            return {"error": str(e)}, 500
  

class CategoryReqObject(ReqObject):
    def __init__(self, cloudinary_config, db_manager):
        super().__init__(cloudinary_config, db_manager)
        self.post_args.add_argument("category_id", type=str, help="Category ID not provided", required=True)

    def update_image(self, document_data, new_image_url, **kwargs):
        categ_id = kwargs['category_id']
        return change_categ_image(document_data, categ_id, new_image_url)


class SubcategoryReqObject(ReqObject):
    def __init__(self, cloudinary_config, db_manager):
        super().__init__(cloudinary_config, db_manager)
        self.post_args.add_argument("category_id", type=str, help="Category ID not provided", required=True)
        self.post_args.add_argument("subcategory_id", type=str, help="Subcategory ID not provided", required=True)

    def update_image(self, document_data, new_image_url, **kwargs):
        categ_id = kwargs['category_id']
        subcateg_id = kwargs['subcategory_id']
        return change_subcateg_image(document_data, categ_id, subcateg_id, new_image_url)


class ProductReqObject(ReqObject):
    def __init__(self, cloudinary_config, db_manager):
        super().__init__(cloudinary_config, db_manager)
        self.post_args.add_argument("category_id", type=str, help="Category ID not provided", required=True)
        self.post_args.add_argument("subcategory_id", type=str, help="Subcategory ID not provided", required=True)
        self.post_args.add_argument("product_id", type=str, help="Product ID not provided", required=True)

    def update_image(self, document_data, new_image_url, **kwargs):
        categ_id = kwargs['category_id']
        subcateg_id = kwargs['subcategory_id']
        product_id = kwargs['product_id']
        return change_product_image(document_data, categ_id, subcateg_id, product_id, new_image_url)
