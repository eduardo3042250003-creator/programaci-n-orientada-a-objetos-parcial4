from models.proyectos_model import ProyectosModel 
from views.views_generales import  ViewsGenerales
class ProyectosController:
    def mostrarProyectosController (self):
        datos = ProyectosModel.consultar()
        # id, ordenProyecto, fechaInicio, estatus, totalPagar, fechaFinal, cometarios
        proyectos_filtrados = []

        if datos:
            for fila in datos:
                proyecto = (
                    fila[0],  
                    fila[5], 
                    fila[1],  
                    fila[4],  
                    fila[9],  
                    fila[2], 
                    fila[3],  
                )
                proyectos_filtrados.append(proyecto)

        return proyectos_filtrados
    def buscarproyectoPorId(self, proyectoID):
        fila = ProyectosModel.consultarPorId(proyectoID)
        # fechaInicio, fechaFinal, estatus, cometarios

        if fila:
            return (
                fila[1],  # fechaInicio
                fila[2],  # fechaFinal
                fila[4],  # estatus
                fila[3],  # cometarios
            )

        return None

    def editarProyectosController(self):
        proyecto1 = ProyectosModel(self.fechaInicio.get_date(), self.fechaFinal.get_date(),self.comentarios.get(), self.estatusAct.get(), None,None, None,None, None) 
        respuesta = proyecto1.actualizar(self.id_seleccionado)
        ViewsGenerales.respuesta_sql(respuesta)
        del proyecto1
    def buscarCobranzaPorId(self,proyectoID):
        fila = ProyectosModel.consultarPorId(proyectoID)

        if fila:
            return ( fila[6], fila[7], fila[8], fila[9], fila[3])
        return None
class CobranzaController:
    def mostrarCobranzasController(self):
        datos = ProyectosModel.consultar2()
        # "  Cobro", "Fecha Entrega ", "Fecha Pago "," Total Pago", "Comentarios ")
        proyectos_filtrados = []

        if datos:
            for fila in datos:
                ("Id", "Estatus ", "  Cobro", "Fecha Entrega ", "Fecha Pago "," Total Pago", "Comentarios ")
                proyecto = (fila[0], fila[4], fila[6], fila[7], fila[8], fila[9], fila[3])
                proyectos_filtrados.append(proyecto)
        return proyectos_filtrados


    def buscarCobranzaPorId(self,proyectoID):
        fila = ProyectosModel.consultarPorId(proyectoID)
        if fila:

            return ( fila[6], fila[7], fila[8], fila[9], fila[3])
        return None

    def editarCobranzasController(self):
    
        cobranza1 = ProyectosModel(None, None,self.comentarios.get(),None, None, self.cobro.get(),self.fechaEntrega.get_date() ,self.fechaPago.get_date(), self.totalPagar.get()) 
        respuesta = cobranza1.actualizarCob(self.id_seleccionado)
        ViewsGenerales.respuesta_sql(respuesta)
        del cobranza1


