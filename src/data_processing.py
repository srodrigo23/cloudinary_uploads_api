def change_categ_image(document_data, categ_id, new_image_url):
    try:
        # Find the category in the menu based on categ_id
        categ = next(
            item for item in document_data['menu']['categorias'] 
            if item['_id']['$oid'] == categ_id
        )
    except StopIteration:
        print(f"Category ID {categ_id} not found.")
        return document_data
    
    # Update the image URL for the specific category
    categ['imagen'] = new_image_url
    return document_data


def change_subcateg_image(document_data, categ_id, subcateg_id, new_image_url):
    try:
        # Find the category based on categ_id
        category = next(
            item for item in document_data['menu']['categorias'] 
            if item['_id']['$oid'] == categ_id
        )
    except StopIteration:
        print(f"Category ID {categ_id} not found.")
        return document_data
    
    try:
        # Find the subcategory based on subcateg_id
        subcategory = next(
            item for item in category['subcategorias'] 
            if item['_id']['$oid'] == subcateg_id
        )
    except StopIteration:
        print(f"Subcategory ID {subcateg_id} not found in category {categ_id}.")
        return document_data
    
    # Update the image URL for the specific subcategory
    subcategory['imagen'] = new_image_url
    
    return document_data


def change_product_image(document_data, categ_id, subcateg_id, product_id, new_image_url):
    try:
        # Find the category based on categ_id
        category = next(
            item for item in document_data['menu']['categorias'] 
            if item['_id']['$oid'] == categ_id
        )
    except StopIteration:
        print(f"Category ID {categ_id} not found.")
        return document_data
    
    try:
        # Find the subcategory based on subcateg_id
        subcategory = next(
            item for item in category['subcategorias'] 
            if item['_id']['$oid'] == subcateg_id
        )
    except StopIteration:
        print(f"Subcategory ID {subcateg_id} not found in category {categ_id}.")
        return document_data
    
    try:
        # Find the product based on product_id
        product = next(
            item for item in subcategory['productos'] 
            if item['_id']['$oid'] == product_id
        )
    except StopIteration:
        print(f"Product ID {product_id} not found in subcategory {subcateg_id}.")
        return document_data
    
    # Update the image URL for the specific product
    product['imagen'] = new_image_url
    
    return document_data
