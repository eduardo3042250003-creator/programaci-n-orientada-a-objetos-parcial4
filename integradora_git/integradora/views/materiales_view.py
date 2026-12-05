from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from controllers import controllers_generales, materiales_controller
from views.views_generales import ViewsGenerales
class MaterialesView():
    def __init__(self, ventana, funcionMenu, cotizacion, tipo, id_mat):
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.tipo = tipo
        self.ventana.geometry("800x600")
        self.cotizacion = cotizacion
        self.id_mat = id_mat
        if self.tipo == "agregar":
            self.agregarMaterialesView()
        elif self.tipo == "editar":
            self.editarMaterialesView()
        elif self.tipo == "validar":
            self.mostrarValidacionesview()
    def regresarACotizaciones(self):
        from views.cotizaciones_view import CotizacionesView
        CotizacionesView(self.ventana, self.crearMenuSuperior)
    def ejecutarTodoIns(self):
        materiales_controller.MaterialesController.agregarMaterialesController(self)
        self.regresarACotizaciones()

    
    def ejecutarTodobor(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            materiales_controller.MaterialesController.editarMaterialesController(self)
            ViewsGenerales.borrarPantalla(self)
            self.regresarACotizaciones()
        else:
            ViewsGenerales.borrarPantalla(self)
            self.regresarACotizaciones()
    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            materiales_controller.MaterialesController.editarMaterialesController(self)
            ViewsGenerales.borrarPantalla(self)
            self.regresarACotizaciones()
        else:
            ViewsGenerales.borrarPantalla(self)
            self.regresarACotizaciones()

    def mostrarValidacionesview(self):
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
        datos = materiales_controller.MaterialesController.consultarCotID(self)
        Label(frame_izq, text="ingrese el id de la cotzacion", font=("Arial", 12, "bold")).pack(anchor="w", pady=5)
        self.idCot = ttk.Combobox(frame_izq, values=datos, state="readonly")
        self.idCot.pack(fill="x", pady=2, padx=10)
  

    
        
        # Botones de Cotizaciones
        framesBtnIzq = tk.Frame(frame_izq)
        framesBtnIzq.pack(fill="x", pady=10)
        

        self.btnAplicar = Button(framesBtnIzq, text="aplicar", command=self.aplicarCot)
        self.btnAplicar.pack(side="right", padx=5)
        self.btnaprobar = Button(framesBtnIzq, text="aprobar", command=self.aprobarCot)
        self.btnaprobar.pack(pady=5)
        self.btnaprobar.config(state=DISABLED)


#---------------------------------- MATRIALES DERECHA--------------------------------
        frame_der = tk.Frame(frame_principal)
        frame_der.grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        Label(frame_der, text="materiales", font=("Arial", 12, "bold")).pack(anchor="w", pady=5)

        frame_tabla_mat = tk.Frame(frame_der)
        frame_tabla_mat.pack(fill="both", expand=True, pady=5)

        columnas_mat = ("ID", "Material", "Descrip.", "Can.", "Prec", "Total", "estatus")
        self.tabla_mat = ttk.Treeview(frame_tabla_mat, columns=columnas_mat, show="headings")

        for col in columnas_mat:
            self.tabla_mat.heading(col, text=col)
            self.tabla_mat.column(col, width=65)

        self.tabla_mat.pack(side="top", fill="both", expand=True)
        self.tabla_mat.bind("<<TreeviewSelect>>", self.alSeleccionaraplicar)

        # Botones de Materiales
        frame_botones_mat = tk.Frame(frame_der)
        frame_botones_mat.pack(fill="x", pady=10)


        idcot=self.idCot.get()
        self.btnCambiarEstatus = Button(frame_botones_mat, text="comprar", command=lambda: materiales_controller.MaterialesController.cambiarEstatus(self, idcot))
        self.btnCambiarEstatus.pack(side="right", padx=5)
        self.btnCambiarEstatus.config(state=DISABLED)
        



    def aplicarCot(self):
        self.btnaprobar.config(state=tk.NORMAL)

        filas = materiales_controller.MaterialesController.materialesPorCotizacion(self, self.idCot.get())

        for fila in self.tabla_mat.get_children():
            self.tabla_mat.delete(fila)
        if filas:
            for item in filas:
                self.tabla_mat.insert("", tk.END, values=item)
        

    def alSeleccionaraplicar(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_mat_seleccionado = valores[0]
            self.btnCambiarEstatus.config(state="normal")


    def aprobarCot(self):
        pregunta = messagebox.askyesno("advertencia", "seguro que deseas aprobar?")
        if pregunta:
            materiales_controller.MaterialesController.cambiarEstatusCot(self, self.idCot.get())
            from proyectos.proyectos import ProyectosMVC
                    
            ProyectosMVC(self.ventana, self.crearMenuSuperior)
        else:
            ViewsGenerales.borrarPantalla(self)
            self.mostrarValidacionesview()    

    def agregarMaterialesView (self):
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        # --- CONFIGURACIÓN DEL SCROLL ---
        canvas = tk.Canvas(contenedor)
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        
        frame_form = tk.Frame(canvas)
        frame_form.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)
        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        # ---------------------------------

        Label(frame_form, text="DATOS DE LOS MATERIALES", font=("Arial", 11, "bold")).pack(pady=5)
        Label(frame_form, text="ingrese el nombre del material").pack(anchor="w", pady=2, padx=10)
        self.nombre = Entry(frame_form, width=40)
        self.nombre.focus()
        self.nombre.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese la descripción del material").pack(anchor="w", pady=2, padx=10)
        self.descripcion = Entry(frame_form, width=40)
        self.descripcion.pack(fill="x", pady=2, padx=10)

        Label(frame_form, text="medida:").pack(anchor="w", pady=2, padx=10)
        self.medida = Entry(frame_form, width=40)
        self.medida.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese el precio del material").pack(anchor="w", pady=2, padx=10)
        self.precio = Entry(frame_form, width=40)
        self.precio.pack(fill="x", pady=2, padx=10)
        Label(frame_form, text="ingrese la cantidad del material").pack(anchor="w", pady=2, padx=10)
        self.cantidad = Entry(frame_form, width=40)
        self.cantidad.pack(fill="x", pady=2, padx=10)


        
        frame_botones = tk.Frame(frame_form)
        frame_botones.pack(pady=15)
        Button(frame_botones, text='agregar', command= self.ejecutarTodoIns).pack(side="left", padx=5)
        Button(frame_botones, text='::Regresar::', command=self.regresarACotizaciones).pack(side="left", padx=5)



        #_---------------------------- metodo editar --------------------------------
    def editarMaterialesView (self):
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


        Label(frame_form, text="nombre").pack(anchor="w", pady=2, padx=10)
        self.nombreAct = Entry(frame_form, width=40)
        self.nombreAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="descripcion").pack(anchor="w", pady=2, padx=10)
        self.descripcionAct = Entry(frame_form, width=40)
        self.descripcionAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="medida").pack(anchor="w", pady=2, padx=10)
        self.medidaAct = Entry(frame_form, width=40)
        self.medidaAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="precio").pack(anchor="w", pady=2, padx=10)
        self.precioAct = Entry(frame_form, width=40)
        self.precioAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="cantidad").pack(anchor="w", pady=2, padx=10)
        self.cantidadAct = Entry(frame_form, width=40)
        self.cantidadAct.pack(fill="x", pady=2, padx=10)
        
        
        frame_botones = tk.Frame(frame_form)
        frame_botones.pack(pady=15)
        Button(frame_botones, text='Borrar', command=self.ejecutarTodobor).pack(side="left", padx=5)
        Button(frame_botones, text='Actualizar', command=self.ejecutarTodoAct).pack(side="left", padx=5)
        Button(frame_botones, text='Regresar', command=self.regresarACotizaciones).pack(side="left", padx=5)
        material = materiales_controller.MaterialesController.buscarMaterialesPorId(self,self.id_mat)
        if material:
          self.nombreAct.delete(0, "end")
          self.nombreAct.insert(0, material[1])
          self.descripcionAct.delete(0, "end")
          self.descripcionAct.insert(0, material[2])
          self.medidaAct.delete(0, "end")
          self.medidaAct.insert(0, material[3])
          self.precioAct.delete(0, "end")
          self.precioAct.insert(0, material[4])
          self.cantidadAct.delete(0, "end")
          self.cantidadAct.insert(0, material[5])
    




