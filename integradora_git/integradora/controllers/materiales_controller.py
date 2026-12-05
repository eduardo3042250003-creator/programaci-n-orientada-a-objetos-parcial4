from models import materiales_model as materialesbd
import tkinter as tk
from tkinter import ttk 
from views.views_generales import  ViewsGenerales
from views import materiales_view
class MaterialesController:

    def agregarMaterialesController(self):
        
        nombre = self.nombre.get()
        descripcion = self.descripcion.get()
        medida = self.medida.get()
        precio = self.precio.get()
        cantidad = self.cantidad.get()
        cotizacion = self.cotizacion

        comprado = 0
        materiales = (nombre, descripcion, medida, precio, cantidad,comprado, cotizacion)

        if nombre and descripcion and medida and precio and cantidad is not None:
            materiales = materialesbd.Materiales(*materiales)
            respuesta = materiales.insertar()
            
        else:
            respuesta = False
        ViewsGenerales.respuesta_sql(respuesta)
        del materiales
    def buscarMaterialesPorId (self, id_mat):  
        material = materialesbd.Materiales.consultarPorID(id_mat)
        return material

    def materialesPorCotizacion(self, id_cot):
        material = materialesbd.Materiales.matID(id_cot)
        lista = []

        if not material:
            return lista

        for fila in material:
            if fila[6] == 0:
                estatus = "No comprado"
            elif fila[6] == 1:
                estatus = "comprado"
            
            lista.append((fila[0], fila[1], fila[2], fila[3],fila[4],fila[5],estatus,))
        return lista
    def editarMaterialesController (self):
        material1 = materialesbd.Materiales(self.nombreAct.get(), self.descripcionAct.get(), self.medidaAct.get(), self.precioAct.get(), self.cantidadAct.get(), "", "")
        respuesta = material1.actualizar(self.id_mat)
        ViewsGenerales.respuesta_sql(respuesta)
        del material1


    def consultarCotID (self):
        return materialesbd.Materiales.consultarCotId()

    def cambiarEstatus (self,idCot):
        #id_mat_seleccionado
        #ViewsGenerales.borrarPantalla(self)
        '''
        filas = MaterialesController.materialesPorCotizacion(self, idCot)

        for fila in self.tabla_mat.get_children():
            self.tabla_mat.delete(fila)
        if filas:
            for item in filas:
                self.tabla_mat.insert("", tk.END, values=item)
        '''
        respuesta = materialesbd.Materiales.marcarAceptada(self.id_mat_seleccionado)

        seleccion = self.tabla_mat.selection()
        if seleccion:
            valores = list(self.tabla_mat.item(seleccion[0], "values"))
            if valores[6] == "No comprado":
                valores[6] = "comprado"
            else:
                valores[6] = "No comprado"
            self.tabla_mat.item(seleccion[0], values=valores)
    def cambiarEstatusCot (self, idCotizacion):
        respuesta = materialesbd.Materiales.cambiarAprobado(idCotizacion)
        ViewsGenerales.respuesta_sql(respuesta)