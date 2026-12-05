from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from tkcalendar import DateEntry

from views.views_generales import  ViewsGenerales
from controllers.proyectos_controller import ProyectosController
from controllers import proyectos_controller, controllers_generales
class ProyectosView():
    def __init__(self, ventana, funcionMenu, ):
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.mostrarProyectosView()

    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            ProyectosController.editarProyectosController(self)
            ViewsGenerales.borrarPantalla(self)
            self.mostrarProyectosView()
        else:
            ViewsGenerales.borrarPantalla(self)
            self.mostrarProyectosView()
    
    def mostrarProyectosView (self):
        from views.views_generales import  ViewsGenerales
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        Label(contenedor, text="proyectos").pack(anchor="w", padx=10, pady=5)
        frame_tabla = tk.Frame(contenedor)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=5)
        columnas = ("id", "proyecto", "inicio", "estatus", "Dias Retraso","fecha fin", "Comentarios ")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        datos = proyectos_controller.ProyectosController.mostrarProyectosController(self)
        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=80)
        if datos:
            for trabajador in datos:
                tabla.insert("", tk.END, values=trabajador)
        tabla.pack(side="top", fill="both", expand=True)
        tabla.bind("<<TreeviewSelect>>", self.alSeleccionar) 
        frame_botones = tk.Frame(contenedor)
        frame_botones.pack(fill="x", padx=10, pady=10)
        self.ButtonEditar = Button(frame_botones, text="Editar", command=self.editarPtoyectosView)
        self.ButtonEditar.pack(side="right", padx=5)
        self.ButtonEditar.config(state=tk.DISABLED)


    def alSeleccionar(self,event):
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_seleccionado = valores[0]
            self.ButtonEditar.config(state="normal")

    def editarPtoyectosView (self):
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        canvas = tk.Canvas(contenedor)
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        frame_form = tk.Frame(canvas)
        frame_form.bind("<Configure>",lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)
        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        Label(frame_form, text=f"id seleccionado {self.id_seleccionado}").pack(anchor="w", pady=2, padx=10)
        Label(frame_form, text="fecha inicio").pack(anchor="w", pady=2, padx=10)
        self.fechaInicio = DateEntry(frame_form, selectmode='day')
        self.fechaInicio.pack(fill="x", pady=2, padx=10)
        Label(frame_form, text="fecha final").pack(anchor="w", pady=2, padx=10)
        self.fechaFinal = DateEntry(frame_form, selectmode='day')
        self.fechaFinal.pack(fill="x", pady=2, padx=10)
        Label(frame_form, text="estatus").pack(anchor="w", pady=2, padx=10)
        datos_estatus = ("por empezar", "en proceso", "terminado" )
        self.estatusAct = ttk.Combobox(frame_form, values=datos_estatus, state="readonly")
        self.estatusAct.pack(fill="x", pady=2, padx=10)
        self.estatusAct.current(0) 
        Label(frame_form, text="comentarios").pack(anchor="w", pady=2, padx=10)
        self.comentarios = Entry(frame_form, width=40)
        self.comentarios.pack(fill="x", pady=2, padx=10)
        frame_botones = tk.Frame(frame_form)
        frame_botones.pack(pady=15)
        Button(frame_botones, text='borrar', command=None).pack(side="left", padx=5)
        Button(frame_botones, text='Actualizar', command=self.ejecutarTodoAct).pack(side="left", padx=5)
        Button(frame_botones, text='Regresar', command=self.mostrarProyectosView).pack(side="left", padx=5) 
        datos = proyectos_controller.ProyectosController.buscarproyectoPorId(self,self.id_seleccionado)
        if datos:
            self.fechaInicio.set_date(datos[0])
            self.fechaFinal.set_date(datos[1])
            self.estatusAct.set(datos[2])
            self.comentarios.delete(0, "end")
            self.comentarios.insert(0, datos[3])
            
class CobranzaView():
    def __init__(self, ventana, funcionMenu, ):
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.mostrarCobranzaView()


    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            proyectos_controller.CobranzaController.editarCobranzasController(self)
            ViewsGenerales.borrarPantalla(self)
            self.mostrarCobranzaView()
        else:
            ViewsGenerales.borrarPantalla(self)
            self.mostrarCobranzaView()

        
    def mostrarCobranzaView (self):
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        Label(contenedor, text="Cobranzas").pack(anchor="w", padx=10, pady=5)
        frame_tabla = tk.Frame(contenedor)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=5)
        columnas = ("Id", "Estatus ", "  Cobro", "Fecha Entrega ", "Fecha Pago "," Total Pago", "Comentarios ")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        datos = proyectos_controller.CobranzaController.mostrarCobranzasController(self)
        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=80)
        if datos:
            for trabajador in datos:
                tabla.insert("", tk.END, values=trabajador)
        tabla.pack(side="top", fill="both", expand=True)
        tabla.bind("<<TreeviewSelect>>", self.alSeleccionar) 
        frame_botones = tk.Frame(contenedor)
        frame_botones.pack(fill="x", padx=10, pady=10)
        self.ButtonEditar = Button(frame_botones, text="Editar", command=self.editarcobranzasView)
        self.ButtonEditar.pack(side="right", padx=5)
        self.ButtonEditar.config(state=tk.DISABLED)


    def alSeleccionar(self,event):
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_seleccionado = valores[0]
            self.ButtonEditar.config(state="normal")


    def editarcobranzasView (self):
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        canvas = tk.Canvas(contenedor)
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        frame_form = tk.Frame(canvas)
        frame_form.bind("<Configure>",lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)
        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        Label(frame_form, text=f"id seleccionado {self.id_seleccionado}").pack(anchor="w", pady=2, padx=10)
        Label(frame_form, text="estatus de Cobro").pack(anchor="w", pady=2, padx=10)
        datos_estatus = ("Pagado", "Pendiente", " Sin Pagar" )
        self.cobro = ttk.Combobox(frame_form, values=datos_estatus, state="readonly")
        self.cobro.pack(fill="x", pady=2, padx=10)
        self.cobro.current(0) 
        Label(frame_form, text="fecha de entrega").pack(anchor="w", pady=2, padx=10)
        self.fechaEntrega = DateEntry(frame_form, selectmode='day')
        self.fechaEntrega.pack(fill="x", pady=2, padx=10)
        Label(frame_form, text="fecha de Pago").pack(anchor="w", pady=2, padx=10)
        self.fechaPago = DateEntry(frame_form, selectmode='day')
        self.fechaPago.pack(fill="x", pady=2, padx=10)
        Label(frame_form, text="total a pagar").pack(anchor="w", pady=2, padx=10)
        self.totalPagar = Entry(frame_form, width=40)
        self.totalPagar.pack(fill="x", pady=2, padx=10)
        Label(frame_form, text="comentarios").pack(anchor="w", pady=2, padx=10)
        self.comentarios = Entry(frame_form, width=40)
        self.comentarios.pack(fill="x", pady=2, padx=10)
        frame_botones = tk.Frame(frame_form)
        frame_botones.pack(pady=15)
        Button(frame_botones, text='borrar', command=None).pack(side="left", padx=5)
        Button(frame_botones, text='Actualizar', command=self.ejecutarTodoAct).pack(side="left", padx=5)
        Button(frame_botones, text='Regresar', command=self.mostrarCobranzaView).pack(side="left", padx=5) 
        datos = proyectos_controller.CobranzaController.buscarCobranzaPorId(self,self.id_seleccionado)

        if datos:
            
            self.cobro.set(datos[0])
            self.fechaEntrega.set_date(datos[1])
            self.fechaPago.set_date(datos[2])
            self.totalPagar.delete(0, "end")
            self.totalPagar.insert(0,datos[3])
            self.comentarios.delete(0, "end")
            self.comentarios.insert(0, datos[4])
