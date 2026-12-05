from models import cotizaciones_model as cotizacionbd
from models import materiales_model as materialesbd
from datetime import date, datetime, timedelta
from views.views_generales import  ViewsGenerales
class CotizacionesController():
    def buscarcotizacionPorId (self,numCot):

        cotizacion = cotizacionbd.Cotizaciones.consultarCotId(numCot)


        dias = cotizacion[5]
        fecha_estimada = date.today() + timedelta(days=dias)

        if cotizacion[4] == None:
            ordencompra = ""
        else :
            ordencompra = cotizacion[4]
        cotizacion_tupla = (cotizacion[0],cotizacion[1], cotizacion[2], cotizacion[3], ordencompra,fecha_estimada, cotizacion[6], cotizacion[7], cotizacion[8])

        return cotizacion_tupla

    def mostrarCotizacionesController (self):
        return cotizacionbd.Cotizaciones.consultarCot()
    
    def buscarMaterialesPorId(self, id):
        materiales = materialesbd.Materiales.consultarId(id)

        if not materiales:
                    return []
        materiales_con_total = []
        for fila in materiales:
            precio_u = float(fila[4])
            cantidad = float(fila[5])
            total = precio_u * cantidad
            fila_formateada = (fila[0], fila[1], fila[2], fila[5], fila[4], total,)
            materiales_con_total.append(fila_formateada)


        return materiales_con_total


    def consultarClientes (self):
        datos =  cotizacionbd.Cotizaciones.consultarNombres()
        clientes = []
        ids = []
        if not datos:
            return ["sin valores"], []
        for dato in datos:
            clientes.append(f"{dato[0]} {dato[1]}")
            ids.append(dato[0])
        return clientes, ids
    def consultartrabajadores (self):
        datos = cotizacionbd.Cotizaciones.obtenerDatosTrab()
        
        trabajadores = []
        ids = []
        if not datos:
            return ["sin valores"], []

        for dato in datos:
            nombres = f"{dato[0]} {dato[1]} {dato[2]}"
            trabajadores.append(nombres)
            ids.append(dato[0])
        return trabajadores, ids
    def agregarCotizacionController (self,datos,idcl,trabajadores,idTrabajadores):

        for i in range(len(datos)):
            if self.idcliente.get() == datos[i]:
                id = idcl [i]

                break
        for i in range(len(trabajadores)):
            if self.revisado.get() == trabajadores[i]:
                rev = idTrabajadores[i]
                break
        fechaRegi = self.registro.get_date()
        hoy = date.today()
        tiempo = (fechaRegi - hoy).days
        cotizacion1 = cotizacionbd.Cotizaciones(self.presupuesto.get(),"nuevo",rev,None,None, tiempo, self.numEmpleados.get(),id, self.descripcion.get() )
        respuesta = cotizacion1.insertar()
        ViewsGenerales.respuesta_sql(respuesta)
        del cotizacion1

    def editarCotizacionController (self,datos,idcl,trabajadores,idTrabajadores):
        fechaRegi = self.registroAct.get_date()
        hoy = date.today()
        tiempo = (fechaRegi - hoy).days
        for i in range(len(datos)):
            if self.idclienteAct.get() == datos[i]:
                id = idcl [i]

                break
        for i in range(len(trabajadores)):
            if self.revisadoAct.get() == trabajadores[i]:
                rev = idTrabajadores[i]
                break

        #total,estado,revisado,ordenCompra,docOrden,tiempo,trabajadores, id_cliente, descripcion):
        cotizacion1 = cotizacionbd.Cotizaciones(self.presupuestoAct.get(),self.estatusAct.get(),rev,self.ordenCompraAct.get(),None,tiempo, self.numEmpleadosAct.get(),id, self.descripcionAct.get() )
        respuesta = cotizacion1.actualizar(self.id_cot_seleccionado)
        ViewsGenerales.respuesta_sql(respuesta)
        del cotizacion1


        """
                    SELECT
                cot.numCotizacion,
                cot.total,
                cot.estado,
                CONCAT_WS(' ', t.id, t.nombre, t.apellido1) AS revisado_por,
                cot.ordenCompra
                cot.tiempo,
                cot.trabajadores,
                CONCAT_WS(' ', cli.id, cli.nombre) AS cliente,
                cot.descripcion
        """
