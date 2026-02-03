from  flask import Flask , jsonify , request


app = Flask(__name__)

items = [
    {
        "id": 1,
        "name": "Learn Python",
        "description": "Study Python basics and practice simple programs"
    },
    {
        "id": 2,
        "name": "Practice Flask",
        "description": "Learn Flask routing, templates, and forms"
    },
    {
        "id": 3,
        "name": "Build To-Do App",
        "description": "Create a simple to-do application using Flask"
    },
    {
        "id": 4,
        "name": "Revise Concepts",
        "description": "Revise Python and Flask concepts learned today"
    },
    {
        "id": 5,
        "name": "Read Documentation",
        "description": "Read official Python and Flask documentation"
    }
] 
 
@app.route('/')
def home():
    return "Welcome To Home Page Of TO-DO List"


## GET  : get all items for ITEMS
@app.route('/items'  ,methods = ['GET'])
def get_items():
    return jsonify(items)


## GET : get items by id 
@app.route('/items/<int:item_id>',methods = ['GET'])
def get_items_by_id(item_id):
    item=next((item for item in items if item["id"]==item_id) ,None)
    if item is None : 
        return jsonify({"error" : "Item not found in list"})
    return jsonify(item)


## POST : add items in app
@app.route('/items' , methods=['POST'])
def create_item():
    if not request.json or not 'name' in request.json:
        return jsonify({"error" :"not in list bud"})
    
    newItem = {
        "id" : items[-1]["id"]+1 if items else 1 , 
        "name" : request.json["name"],
        "description" : request.json["description"]
    }
    items.append(newItem)
    return jsonify(newItem)

## Put : Update an existing Task
@app.route('/items/<int:item_id>' , methods = ['PUT'])
def update_item(item_id):
    item  =next((item for item in items if item['id']==item_id) ,None)
    if item is None:
        return jsonify({"error" :"not in list bud"})
    item['name'] =  request.json.get('name' , item["name"])
    item['description'] =  request.json.get('description' , item["description"])
    return jsonify(item)


## DELETE : 
@app.route('/items/<int:item_id>'  ,methods = ['DELETE'])
def delete_items(item_id):
    global items
    items =next((items for item in items if item['id'] == item_id))
    return jsonify({"result" : "ITEM DELETED"})


if __name__ =='__main__':
    app.run(debug=True)

