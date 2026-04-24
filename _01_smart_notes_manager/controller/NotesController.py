from utils.response import success, error
from _01_smart_notes_manager.model.NotesModel import NotesModel

class NotesController:

    def __init__(self):
        self.notesmodel = NotesModel()

    def create_note(self,body):
        data = self.notesmodel.create(body)
        return success(data, "Note Created")

    def update_note(self,body):
        result = self.notesmodel.update(body)

        if(result["rowcount"] > 0):
            return success(result,"Note updated successfully.")
        else:
            return error("Error while updating note.")

    def delete_note(self,body):
        print(body)
        result = self.notesmodel.delete(body)

        if(result > 0):
            return success(result,"Note deleted successfully.")
        else:
            return error("Error while deleting note.")

    def fetAllNotes(self,limit,offset):
        return success(
            self.notesmodel.fetch(limit,offset),
            ""
        )
