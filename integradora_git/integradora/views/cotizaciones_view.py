from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from controllers import controllers_generales, cotizaciones_controller
from views.views_generales import ViewsGenerales

from tkcalendar import DateEntry
from datetime import date, datetime, timedelta
from views.materiales_view import MaterialesView
class CotizacionesView:
    def __init__(self, ventana, funcionMenu):
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.mostrarCotizacionesView()
##par llamar y tener conexion con el modulo de materiales
    def irAMaterialesView(self,cotizacion_id, tipo, id_mat):

        MaterialesView(self.ventana, self.crearMenuSuperior, cotizacion_id, tipo,id_mat)

    def ejecutarTodoIns (self,datos,idcl,trabajadores,idTrabajadores):
        cotizaciones_controller.CotizacionesController.agregarCotizacionController(self, datos,idcl,trabajadores,idTrabajadores)
        ViewsGenerales.borrarPantalla(self)
        self.mostrarCotizacionesView()
        
    def ejecutarTodoAct(self,datos,idcl,trabajadores,idTrabajadores,estado):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            cotizaciones_controller.CotizacionesController.editarCotizacionController(self,datos,idcl,trabajadores,idTrabajadores)
            ViewsGenerales.borrarPantalla(self)
            if estado =="aceptado":
                self.irAMaterialesView(self.ventana, self.crearMenuSuperior, None, "validar", None)
            else:
                self.mostrarCotizacionesView()
        else:
            ViewsGenerales.borrarPantalla(self)
            self.mostrarCotizacionesView()
            
    def mostrarCotizacionesView(self):
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)

        self.crearMenuSuperior(contenedor)
        frame_principal = tk.Frame(contenedor)
        frame_principal.pack(fill="both", expand=True, padx=10, pady=10)
        frame_principal.grid_columnconfigure(0, weight=1, uniform="mitad")
        frame_principal.grid_columnconfigure(1, weight=1, uniform="mitad")
        frame_principal.grid_rowconfigure(0, weight=1)

        frame_izq = tk.Frame(frame_principal)
        frame_izq.grid(row=0, column=0, sticky="nsew", padx=(0, 5))

        Label(frame_izq, text="Cotizacion", font=("Arial", 12, "bold")).pack(anchor="w", pady=5)
        
        frame_tabla_cot = tk.Frame(frame_izq)
        frame_tabla_cot.pack(fill="both", expand=True, pady=5)
        
        columnas_cot = ("Id", "Cliente", "presupuesto", "Descrip.", "Estatus")
        tabla_cot = ttk.Treeview(frame_tabla_cot, columns=columnas_cot, show="headings")
        

        datos_cot = cotizaciones_controller.CotizacionesController.mostrarCotizacionesController(self) 
        
        for col in columnas_cot:
            tabla_cot.heading(col, text=col)
            tabla_cot.column(col, width=70)
            
        if datos_cot:
            for item in datos_cot:
                tabla_cot.insert("", tk.END, values=item)
                
        tabla_cot.pack(side="top", fill="both", expand=True)
        tabla_cot.bind("<<TreeviewSelect>>", self.alSeleccionarCotizacion)
        
        # Botones de Cotizaciones
        frame_botones_cot = tk.Frame(frame_izq)
        frame_botones_cot.pack(fill="x", pady=10)
        
        Button(frame_botones_cot, text="Agregar", command=self.agregarCotizacionView).pack(side="right", padx=5)

        self.btnEditarCot = Button(frame_botones_cot, text="Editar", command=self.editarcotizacionesview)
        self.btnEditarCot.pack(side="right", padx=5)
        self.btnEditarCot.config(state=tk.DISABLED)

#---------------------------------- MATRIALES DERECHA--------------------------------
        frame_der = tk.Frame(frame_principal)
        frame_der.grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        Label(frame_der, text="materiales", font=("Arial", 12, "bold")).pack(anchor="w", pady=5)
        
        frame_tabla_mat = tk.Frame(frame_der)
        frame_tabla_mat.pack(fill="both", expand=True, pady=5)
        
        columnas_mat = ("ID", "Material", "Descrip.", "Can.", "Prec", "Total")
        self.tabla_mat = ttk.Treeview(frame_tabla_mat, columns=columnas_mat, show="headings")
        
        datos_mat = ""
        
        for col in columnas_mat:
            self.tabla_mat.heading(col, text=col)
            self.tabla_mat.column(col, width=65)
            
        if datos_mat:
            for item in datos_mat:
                self.tabla_mat.insert("", tk.END, values=item)
                
        self.tabla_mat.pack(side="top", fill="both", expand=True)
        self.tabla_mat.bind("<<TreeviewSelect>>", self.alSeleccionarMaterial)
        
        # Botones de Materiales
        frame_botones_mat = tk.Frame(frame_der)
        frame_botones_mat.pack(fill="x", pady=10)
        
       
        self.btnAgregarMat = Button(frame_botones_mat, text="Agregar", command=lambda: self.irAMaterialesView(self.id_cot_seleccionado,"agregar",None))
        self.btnAgregarMat.pack(side="right", padx=5)
        self.btnAgregarMat.config(state=tk.DISABLED)

        self.btnEditarMat = Button(frame_botones_mat, text="Editar", command=lambda: self.irAMaterialesView(self.id_cot_seleccionado,"editar",self.id_mat_seleccionado))
        self.btnEditarMat.pack(side="right", padx=5)
        self.btnEditarMat.config(state=tk.DISABLED)

    def agregarCotizacionView(self):
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        # --- CONFIGURACIÓN DEL SCROLL ---
        canvas = tk.Canvas(contenedor)
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        frame_form = tk.Frame(canvas)
        frame_form.bind("<Configure>",lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)

        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        Label(frame_form, text="DATOS DE LA COTIZACIÓN", font=("Arial", 11, "bold")).pack(pady=5)
        datos,idcl = cotizaciones_controller.CotizacionesController.consultarClientes(self)
    
        Label(frame_form, text="selecione cliente").pack(anchor="w", pady=2, padx=10)
        self.idcliente = ttk.Combobox(frame_form, values=datos, state="readonly")
        
        self.idcliente.pack(fill="x", pady=2, padx=10)

        trabajadores,idTrabajadores = cotizaciones_controller.CotizacionesController.consultartrabajadores(self)
        Label(frame_form, text="ingrese el usuario que reviso").pack(anchor="w", pady=2, padx=10)
        
        self.revisado = ttk.Combobox(frame_form, values=trabajadores, state="readonly")
        self.revisado.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese la fecha estimada de entrega").pack(anchor="w", pady=2, padx=10)
        self.registro = DateEntry(frame_form, selectmode='day')
        self.registro.pack(fill="x", pady=2, padx=10)

        Label(frame_form, text="presupuesto del cliente").pack(anchor="w", pady=2, padx=10)
        self.presupuesto = Entry(frame_form, width=40)
        self.presupuesto.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese cuantos empleados necesita").pack(anchor="w", pady=2, padx=10)
        self.numEmpleados = Entry(frame_form, width=40)
        self.numEmpleados.pack(fill="x", pady=2, padx=10)

        Label(frame_form, text="ingrese descripcion del proyecto:").pack(anchor="w", pady=2, padx=10)
        self.descripcion = Entry(frame_form, width=40)
        self.descripcion.pack(fill="x", pady=2, padx=10)
        
        frame_botones = tk.Frame(frame_form)
        frame_botones.pack(pady=15)
        Button(frame_botones, text='agregar', command=lambda: self.ejecutarTodoIns(datos,idcl,trabajadores,idTrabajadores)).pack(side="left", padx=5)
        Button(frame_botones, text='::Regresar::', command=self.mostrarCotizacionesView).pack(side="left", padx=5)

    def editarcotizacionesview(self):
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

        Label(frame_form, text="editar cotizacion", font=("Arial", 11, "bold")).pack(pady=5)
        datos,idcl = cotizaciones_controller.CotizacionesController.consultarClientes(self)
    
        Label(frame_form, text="selecione cliente").pack(anchor="w", pady=2, padx=10)
        self.idclienteAct = ttk.Combobox(frame_form, values=datos, state="readonly")
        
        self.idclienteAct.pack(fill="x", pady=2, padx=10)

        trabajadores,idTrabajadores =  cotizaciones_controller.CotizacionesController.consultartrabajadores(self)
        Label(frame_form, text="ingrese el usuario que reviso").pack(anchor="w", pady=2, padx=10)
        self.revisadoAct = ttk.Combobox(frame_form, values=trabajadores, state="readonly")
        self.revisadoAct.pack(fill="x", pady=2, padx=10)
        Label(frame_form, text="ingrese la fecha estimada de entrega").pack(anchor="w", pady=2, padx=10)

        self.registroAct = DateEntry(frame_form, selectmode='day')
        self.registroAct.pack(fill="x", pady=2, padx=10)

        Label(frame_form, text="presupuesto del cliente").pack(anchor="w", pady=2, padx=10)
        self.presupuestoAct = Entry(frame_form, width=40)
        self.presupuestoAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese cuantos empleados necesita").pack(anchor="w", pady=2, padx=10)
        self.numEmpleadosAct = Entry(frame_form, width=40)
        self.numEmpleadosAct.pack(fill="x", pady=2, padx=10)

        Label(frame_form, text="ingrese descripcion del proyecto:").pack(anchor="w", pady=2, padx=10)
        self.descripcionAct = Entry(frame_form, width=40)
        self.descripcionAct.pack(fill="x", pady=2, padx=10)
        datos_estatus = ("nuevo", "en revision", "aceptado" )
        self.estatusAct = ttk.Combobox(frame_form, values=datos_estatus, state="readonly")
        self.estatusAct.pack(fill="x", pady=2, padx=10)
        self.estatusAct.current(0) 
        Label(frame_form, text="ingrese la orden de compra del proyecto").pack(anchor="w", pady=2, padx=10)
        self.ordenCompraAct = Entry(frame_form, width=40)
        self.ordenCompraAct.pack(fill="x", pady=2, padx=10)
        cotizacion1 = cotizaciones_controller.CotizacionesController.buscarcotizacionPorId(self, self.id_cot_seleccionado)

        frame_botones = tk.Frame(frame_form)
        frame_botones.pack(pady=15)
        Button(frame_botones, text='Borrar',state=DISABLED, command=None).pack(side="left", padx=5)
        Button(frame_botones, text='Actualizar', command=lambda: self.ejecutarTodoAct(datos,idcl,trabajadores,idTrabajadores,cotizacion1[2])).pack(side="left", padx=5)
        Button(frame_botones, text='Regresar', command=self.mostrarCotizacionesView).pack(side="left", padx=5)
        if cotizacion1:
                    
                    self.idclienteAct.set(cotizacion1[7])
                    self.revisadoAct.set(cotizacion1[3])
                    self.registroAct.set_date( cotizacion1[5])
                    self.presupuestoAct.delete(0, "end")
                    self.presupuestoAct.insert(0, cotizacion1[1])
                    self.numEmpleadosAct.delete(0, "end")
                    self.numEmpleadosAct.insert(0, cotizacion1[6])
                    self.descripcionAct.delete(0, "end")
                    self.descripcionAct.insert(0, cotizacion1[8])
                    self.estatusAct.set(cotizacion1[2])
                    self.ordenCompraAct.delete(0,"end")
                    self.ordenCompraAct.insert(0,cotizacion1[4])

        #self.registroAct.set_date(trabajador[10])
    def alSeleccionarCotizacion(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_cot_seleccionado = valores[0]
            self.btnEditarCot.config(state="normal")
            self.btnAgregarMat.config(state="normal")
            for fila in self.tabla_mat.get_children():
                self.tabla_mat.delete(fila)
            materiales = cotizaciones_controller.CotizacionesController.buscarMaterialesPorId(self, self.id_cot_seleccionado)
            if materiales:
                for mat in materiales:
                    self.tabla_mat.insert("", tk.END, values=mat)

    def alSeleccionarMaterial(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_mat_seleccionado = valores[0]
            self.btnEditarMat.config(state="normal")



