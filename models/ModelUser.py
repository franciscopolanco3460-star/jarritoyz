from models.entities.User import User

class ModelUser():
    @classmethod
    def signin(self, db, usuario):
       
        try:
            selUsuario = db.connection.cursor()
            selUsuario.execute("SELECT * FROM usuario WHERE correo=%s",(usuario.correo,))
            u = selUsuario.fetchone()
            if u is not None:
                return User(u['id'],u['nombre'],u['correo'],User.validarClave(u['clave'],usuario.clave),u['perfil'],)
            else:
                return None
        except Exception as ex:
            raise Exception(ex)
    @classmethod    
    def get_by_id(self, db, id):
        try:
            selUsuario = db.connection.cursor()
            selUsuario.execute("SELECT * FROM usuario WHERE id=%s",(id,))
            u = selUsuario.fetchone()
            if u is not None:
                return User(u['id'], u['nombre'], u['correo'], u['clave'], u['perfil'])
            else:
                return None
        except Exception as ex:
            raise Exception(ex)
