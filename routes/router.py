import json
from urllib.parse import urlparse, parse_qs
from utils.response import error

from controllers.auth.auth_controller import AuthController

from _01_smart_notes_manager.controller.NotesController import NotesController

class Router:

    @staticmethod
    def handle(path, method, body):
        print(path) # This is printing "/snm/fetch_notes?limit=10&offset=0"
        # Use 'in' instead of '.includes'
        data = {}
        parsed_url = urlparse(path) # path,query
        query_params = parse_qs(parsed_url.query)

        limit = int(query_params.get("limit", [1000])[0])
        offset = int(query_params.get("offset",[0])[0]) 

        if(method=="POST" or method=="PUT"):
                data = json.loads(body.decode('utf-8'))

        if "/auth" in path:
            # Use '==' for comparison
            # Assuming login is a @staticmethod or @classmethod
            return AuthController.login(data,path)
        
        ### Smart Note Manager ####
        if path.startswith("/snm"):
            notescontroller = NotesController()
            if "/create_note" in path and method == "POST":
                return notescontroller.create_note(data)

            if "/update_note" in path and method == "PUT":
                return notescontroller.update_note(data)

            if "/delete_note/" in path and method == "DELETE":
                print(path)
                note_id = path.split("/")[-1]
                return notescontroller.delete_note(note_id)
                
            if "/fetch_notes" in path and method == "GET":
                return notescontroller.fetAllNotes(limit,offset)
        #### End Smart Note Manager ####


        return error("Route not found")