import customtkinter as ctk  # Importar librería CustomTkinter para crear interfaces gráficas modernas
import mysql.connector  # Importar librería para conectar con base de datos MySQL
from tkinter import messagebox  # Importar módulo para mostrar ventanas de mensaje (alertas, errores, confirmaciones)
import CTkTable as t  # Importar librería CTkTable para crear tablas en CustomTkinter

def cambiar_color_campo(entry, event=None):  # Función para cambiar color según el contenido del campo
    if entry.get().strip():  # Si el campo tiene contenido (sin espacios vacíos)
        entry.configure(fg_color="#E8F5E8", border_color="#10B981")  # Color verde claro con borde verde
    else:  # Si el campo está vacío
        entry.configure(fg_color="#FFE8E8", border_color="#EF4444")  # Color rojo claro con borde rojo

def navegar_enter(event, siguiente_campo):  # Función para navegar con Enter al siguiente campo
    siguiente_campo.focus()  # Enfocar el siguiente campo
    return "break"  # Evitar que se procese el Enter por defecto

def restaurar_colores_normales():  # Función para restaurar colores normales (blanco)
    campos = [detalle_codigo, detalle_nombre, detalle_presentacion, detalle_obs, detalle_licencia, detalle_fecha, detalle_civil, detalle_telefono, detalle_direccion]
    for campo in campos:
        campo.configure(fg_color="white", border_color="#E5E7EB")  # Color blanco normal

def conectar_bd():  # Definir función para establecer conexión con la base de datos
    try:  # Iniciar bloque try para manejar posibles errores de conexión
        conn = mysql.connector.connect(  # Crear conexión a MySQL con los parámetros especificados
            host="localhost",  # Especificar que el servidor MySQL está en la máquina local
            user="root",  # Establecer el usuario de MySQL como "root"
            password="",  # Establecer contraseña vacía (sin contraseña)
            database="sindicatomricos2"  # Especificar el nombre de la base de datos a usar
            )
        return conn  # Retornar la conexión si fue exitosa
    except mysql.connector.Error as err:  # Capturar cualquier error de MySQL que pueda ocurrir
            messagebox.showerror("Error de Base de datos", f"Error al conectar con la base de datos: {err}")  # Mostrar mensaje de error al usuario
            return None  # Retornar None si la conexión falló

def insertar_chofer(nombre, apellido, ci, fecha_ingreso, licencia, fecha_nacimiento, estado_civil, telefono, direccion):  # Definir función para insertar un nuevo chofer, recibe 5 parámetros
    conexion = conectar_bd()  # Llamar a la función conectar_bd() para obtener una conexión
    if conexion:  # Verificar si la conexión fue exitosa (no es None)
        cursor = conexion.cursor()  # Crear un cursor para ejecutar consultas SQL
        consulta_sql = "INSERT INTO chofer (ci,nombre,apellido,licencia,fecha_ingreso,estado,fecha_nacimiento,estado_civil,telefono,direccion) VALUES (%s,%s,%s,%s,%s,'ACTIVO',%s,%s,%s,%s)"  # Definir consulta SQL para insertar nuevo chofer
        try:  # Iniciar bloque try para manejar errores de inserción
            cursor.execute(consulta_sql, (ci,nombre,apellido,licencia,fecha_ingreso,fecha_nacimiento,estado_civil,telefono,direccion))  # Ejecutar la consulta SQL con los parámetros proporcionados
            conexion.commit()  # Confirmar los cambios en la base de datos
            listar_choferes()  # Llamar función para actualizar la tabla y mostrar el nuevo registro
            messagebox.showinfo("Éxito", "Chofer registrado con éxito")  # Mostrar mensaje de éxito al usuario
        except mysql.connector.Error as err:  # Capturar errores específicos de MySQL durante la inserción
            messagebox.showerror("Error", f"Error al insertar chofer: {err}")  # Mostrar mensaje de error específico
        finally:  # Bloque finally que siempre se ejecuta, sin importar si hubo error o no
            cursor.close()  # Cerrar el cursor para liberar recursos
            conexion.close()  # Cerrar la conexión para liberar recursos

def actualizar_chofer():  # Definir función para actualizar datos de un chofer existente
    try:  # Iniciar bloque try para manejar errores
        id_chofer = id_seleccionado  # Obtener el ID del chofer seleccionado de la variable global
        nombre = detalle_nombre.get()  # Obtener el texto del campo nombre
        apellido = detalle_presentacion.get()  # Obtener el texto del campo apellido
        ci = detalle_obs.get()  # Obtener el texto del campo CI
        fecha_ingreso = detalle_codigo.get()  # Obtener el texto del campo fecha de ingreso
        licencia = detalle_licencia.get()  # Obtener el texto del campo licencia
        fecha_nacimiento = detalle_fecha.get()  # Obtener el texto del campo fecha de nacimiento
        estado_civil = detalle_civil.get()  # Obtener el texto del campo estado civil
        telefono = detalle_telefono.get()  # Obtener el texto del campo teléfono
        direccion = detalle_direccion.get()  # Obtener el texto del campo dirección
        
        if ci and nombre and apellido and licencia and fecha_ingreso and fecha_nacimiento and estado_civil and telefono and direccion:  # Verificar que todos los campos tengan contenido
            conexion = conectar_bd()  # Establecer conexión con la base de datos
            if conexion:  # Verificar si la conexión fue exitosa
                cursor = conexion.cursor()  # Crear cursor para ejecutar consultas
                consulta_sql = "UPDATE chofer SET ci=%s,nombre=%s,apellido=%s,licencia=%s,fecha_ingreso=%s,estado='ACTIVO',fecha_nacimiento=%s,estado_civil=%s,telefono=%s,direccion=%s WHERE id=%s"  # Definir consulta SQL de actualización
                try:  # Iniciar bloque try para manejar errores de actualización
                    cursor.execute(consulta_sql, (ci, nombre, apellido, licencia, fecha_ingreso, fecha_nacimiento, estado_civil, telefono, direccion, id_chofer))  # Ejecutar consulta con los nuevos datos
                    conexion.commit()  # Confirmar los cambios en la base de datos
                    listar_choferes()  # Actualizar la tabla para mostrar los cambios
                    limpiar_campos()  # Limpiar y deshabilitar los campos del formulario
                    messagebox.showinfo("Éxito", "Chofer actualizado con éxito")  # Mostrar mensaje de éxito
                except mysql.connector.Error as err:  # Capturar errores de MySQL durante la actualización
                    messagebox.showerror("Error", f"Error al actualizar chofer: {err}")  # Mostrar mensaje de error
                finally:  # Bloque que siempre se ejecuta
                    cursor.close()  # Cerrar cursor
                    conexion.close()  # Cerrar conexión
        else:  # Si algún campo está vacío
            messagebox.showwarning("Advertencia", "Complete todos los campos.")  # Mostrar advertencia al usuario
    except NameError:  # Capturar error si no hay chofer seleccionado (variable id_seleccionado no existe)
        messagebox.showwarning("Advertencia", "Seleccione un chofer de la tabla primero.")  # Mostrar advertencia

def eliminar_chofer():  # Definir función para eliminar un chofer de la base de datos
    try:  # Iniciar bloque try para manejar errores
        id_chofer = id_seleccionado  # Obtener ID del chofer seleccionado
        respuesta = messagebox.askyesno("Confirmar", "¿Está seguro de eliminar este chofer?")  # Mostrar ventana de confirmación
        if respuesta:  # Si el usuario confirma la eliminación
            conexion = conectar_bd()  # Establecer conexión con la base de datos
            if conexion:  # Verificar si la conexión fue exitosa
                cursor = conexion.cursor()  # Crear cursor para ejecutar consultas
                consulta_sql = "DELETE FROM chofer WHERE id=%s"  # Definir consulta SQL para eliminar chofer
                try:  # Iniciar bloque try para manejar errores de eliminación
                    cursor.execute(consulta_sql, (id_chofer,))  # Ejecutar consulta de eliminación
                    conexion.commit()  # Confirmar los cambios en la base de datos
                    listar_choferes()  # Actualizar la tabla para reflejar la eliminación
                    limpiar_campos()  # Limpiar los campos del formulario
                    messagebox.showinfo("Éxito", "Chofer eliminado con éxito")  # Mostrar mensaje de éxito
                except mysql.connector.Error as err:  # Capturar errores de MySQL durante la eliminación
                    messagebox.showerror("Error", f"Error al eliminar chofer: {err}")  # Mostrar mensaje de error
                finally:  # Bloque que siempre se ejecuta
                    cursor.close()  # Cerrar cursor
                    conexion.close()  # Cerrar conexión
    except NameError:  # Capturar error si no hay chofer seleccionado
        messagebox.showwarning("Advertencia", "Seleccione un chofer de la tabla primero.")  # Mostrar advertencia

def habilitar_campos():  # Definir función para habilitar todos los campos de entrada
    detalle_codigo.configure(state="normal")  # Cambiar estado del campo fecha a "normal" (editable)
    detalle_nombre.configure(state="normal")  # Cambiar estado del campo nombre a "normal" (editable)
    detalle_presentacion.configure(state="normal")  # Cambiar estado del campo apellido a "normal" (editable)
    detalle_obs.configure(state="normal")  # Cambiar estado del campo CI a "normal" (editable)
    detalle_licencia.configure(state="normal")  # Cambiar estado del campo licencia a "normal" (editable)
    detalle_fecha.configure(state="normal")  # Cambiar estado del campo fecha de nacimiento a "normal" (editable)
    detalle_civil.configure(state="normal")  # Cambiar estado del campo estado civil a "normal" (editable)
    detalle_telefono.configure(state="normal")  # Cambiar estado del campo teléfono a "normal" (editable)
    detalle_direccion.configure(state="normal")
    
def deshabilitar_campos():  # Definir función para deshabilitar todos los campos de entrada
    detalle_codigo.configure(state="disabled")  # Cambiar estado del campo fecha a "disabled" (solo lectura)
    detalle_nombre.configure(state="disabled")  # Cambiar estado del campo nombre a "disabled" (solo lectura)
    detalle_presentacion.configure(state="disabled")  # Cambiar estado del campo apellido a "disabled" (solo lectura)
    detalle_obs.configure(state="disabled")  # Cambiar estado del campo CI a "disabled" (solo lectura)
    detalle_licencia.configure(state="disabled")  # Cambiar estado del campo licencia a "disabled" (solo lectura)
    detalle_fecha.configure(state="disabled")  # Cambiar estado del campo fecha de nacimiento a "disabled" (solo lectura)
    detalle_civil.configure(state="disabled")  # Cambiar estado del campo estado civil a "disabled" (solo lectura)
    detalle_telefono.configure(state="disabled")  # Cambiar estado del campo teléfono a "disabled" (solo lectura)
    detalle_direccion.configure(state="disabled")
    restaurar_colores_normales()  # Restaurar colores normales al deshabilitar
    
def limpiar_campos():  # Definir función para limpiar todos los campos y luego deshabilitarlos
    habilitar_campos()  # Llamar función para habilitar campos (necesario para poder borrar contenido)
    detalle_codigo.delete(0, 'end')  # Borrar todo el contenido del campo fecha (desde posición 0 hasta el final)
    detalle_nombre.delete(0, 'end')  # Borrar todo el contenido del campo nombre
    detalle_presentacion.delete(0, 'end')  # Borrar todo el contenido del campo apellido
    detalle_obs.delete(0, 'end')  # Borrar todo el contenido del campo CI
    detalle_fecha.delete(0, 'end')  # Borrar todo el contenido del campo fecha de nacimiento
    detalle_civil.delete(0, 'end')  # Borrar todo el contenido del campo estado civil
    detalle_telefono.delete(0, 'end')  # Borrar todo el contenido del campo teléfono
    detalle_direccion.delete(0, 'end')  # B
    detalle_licencia.delete(0, 'end')  # Borrar todo el contenido del campo licencia
    deshabilitar_campos()  # Llamar función para deshabilitar campos después de limpiarlos
        
def habilitar_insertar():  # Definir función para preparar los campos para insertar un nuevo chofer
    habilitar_campos()  # Habilitar todos los campos para permitir escritura
    limpiar_campos_solo()  # Limpiar el contenido de los campos sin cambiar su estado
    # Poner todas las cajas en rojo al habilitar para nuevo chofer
    campos = [detalle_codigo, detalle_nombre, detalle_presentacion, detalle_obs, detalle_licencia, detalle_fecha, detalle_civil, detalle_telefono, detalle_direccion]
    for campo in campos:
        campo.configure(fg_color="#FFE8E8", border_color="#EF4444")  # Color rojo claro con borde rojo

def limpiar_campos_solo():  # Definir función para limpiar campos sin cambiar su estado (habilitado/deshabilitado)
    detalle_codigo.delete(0, 'end')  # Borrar contenido del campo fecha sin cambiar su estado
    detalle_nombre.delete(0, 'end')  # Borrar contenido del campo nombre sin cambiar su estado
    detalle_presentacion.delete(0, 'end')  # Borrar contenido del campo apellido sin cambiar su estado
    detalle_obs.delete(0, 'end')  # Borrar contenido del campo CI sin cambiar su estado
    detalle_licencia.delete(0, 'end')  # Borrar contenido del campo licencia sin cambiar su estado
    detalle_fecha.delete(0, 'end')  # Borrar contenido del campo fecha de nacimiento sin cambiar su estado
    detalle_civil.delete(0, 'end')  # Borrar contenido del campo estado
    detalle_telefono.delete(0, 'end')  # Borrar contenido del campo teléfono sin cambiar su estado
    detalle_direccion.delete(0, 'end')  # Borrar contenido del campo dirección
    
def guardar():  # Definir función para validar y guardar un nuevo chofer
    ci = detalle_obs.get()  # Obtener el valor del campo CI
    nombre = detalle_nombre.get()  # Obtener el valor del campo nombre
    apellido = detalle_presentacion.get()  # Obtener el valor del campo apellido
    licencia = detalle_licencia.get()  # Obtener el valor del campo licencia
    fecha_ingreso = detalle_codigo.get()  # Obtener el valor del campo fecha de ingreso
    fecha_nacimiento = detalle_fecha.get()  # Obtener el valor del campo fecha de nacimiento
    estado_civil = detalle_civil.get()  # Obtener el valor del campo estado civil
    telefono = detalle_telefono.get()  # Obtener el valor del campo teléfono
    direccion = detalle_direccion.get()  # Obtener el valor del campo dirección
    
    if nombre and apellido and ci and fecha_ingreso and licencia and fecha_nacimiento and estado_civil and telefono and direccion:  # Verificar que todos los campos tengan contenido
        insertar_chofer(nombre, apellido, ci, fecha_ingreso, licencia, fecha_nacimiento, estado_civil, telefono, direccion)  # Llamar función para insertar el chofer en la base de datos
        deshabilitar_campos()  # Deshabilitar los campos después de guardar
        limpiar_campos()  # Limpiar los campos después de guardar
    else:  # Si algún campo está vacío
        messagebox.showwarning("Advertencia", "Por favor, completa todos los campos.")  # Mostrar mensaje de advertencia

def seleccionar_fila(info):  # Definir función que se ejecuta cuando se hace clic en una fila de la tabla
    fila = info["row"]  # Obtener el número de fila que fue seleccionada
    if fila > 0:  # Verificar que no sea la fila de cabecera (fila 0)
        conexion = conectar_bd()  # Establecer conexión con la base de datos
        if conexion:  # Verificar si la conexión fue exitosa
            cursor = conexion.cursor()  # Crear cursor para ejecutar consultas
            consulta_sql = "SELECT id,ci,nombre,apellido,licencia,fecha_ingreso,estado,fecha_nacimiento,estado_civil,telefono,direccion FROM chofer"  # Definir consulta para obtener todos los choferes
            cursor.execute(consulta_sql)  # Ejecutar la consulta
            registros = cursor.fetchall()  # Obtener todos los registros de la consulta
            
            if fila-1 < len(registros):  # Verificar que la fila seleccionada existe en los datos (fila-1 porque la tabla incluye cabecera)
                registro = registros[fila-1]  # Obtener el registro correspondiente a la fila seleccionada
                habilitar_campos()  # Habilitar los campos para poder cargar los datos
                limpiar_campos_solo()  # Limpiar los campos sin cambiar su estado
                detalle_codigo.insert(0, registro[5])  # Cargar fecha de ingreso (índice 5) en el campo correspondiente
                detalle_nombre.insert(0, registro[2])  # Cargar nombre (índice 2) en el campo correspondiente
                detalle_presentacion.insert(0, registro[3])  # Cargar apellido (índice 3) en el campo correspondiente
                detalle_obs.insert(0, registro[1])  # Cargar CI (índice 1) en el campo correspondiente
                detalle_licencia.insert(0, registro[4])  # Cargar licencia (índice 4) en el campo correspondiente
                detalle_fecha.insert(0, registro[7])  # Cargar fecha de nacimiento (índice 7) en el campo correspondiente
                detalle_civil.insert(0, registro[8])  # Cargar estado civil (índice 8) en el campo correspondiente
                detalle_telefono.insert(0, registro[9])  # Cargar teléfono (índice 9) en el campo correspondiente
                detalle_direccion.insert(0, registro[10])  # Cargar dirección (índice 10) en el campo correspondiente
                
                
                global id_seleccionado  # Declarar que vamos a usar la variable global id_seleccionado
                id_seleccionado = registro[0]  # Guardar el ID del chofer (índice 0) en la variable global
            
            cursor.close()  # Cerrar el cursor para liberar recursos
            conexion.close()  # Cerrar la conexión para liberar recursos

def listar_choferes():  # Definir función para cargar y mostrar todos los choferes en la tabla
    conexion = conectar_bd()  # Establecer conexión con la base de datos
    if conexion and conexion.is_connected():  # Verificar que la conexión sea exitosa y esté activa
        cursor=conexion.cursor()  # Crear cursor para ejecutar consultas
        consulta_sql = "SELECT id,ci,nombre,apellido,licencia,fecha_ingreso,estado,fecha_nacimiento,estado_civil,telefono,direccion FROM chofer"  # Definir consulta para obtener todos los datos de choferes
        cursor.execute(consulta_sql)  # Ejecutar la consulta SQL
        registros=cursor.fetchall()  # Obtener todos los registros resultantes de la consulta
        cabecera = ["ID", "CI", "Nombre", "Apellido", "Licencia", "Fecha de Ingreso", "Estado", "Fecha de Nacimiento", "Estado Civil", "Teléfono", "Dirección"]  # Definir los títulos de las columnas de la tabla
        totalregistros=[cabecera]+list(registros)  # Combinar la cabecera con los registros para formar la tabla completa
        
        for widget in listadomed_frame.winfo_children():  # Iterar sobre todos los widgets hijos del frame de la tabla
            widget.destroy()  # Eliminar cada widget existente para limpiar la tabla anterior
        tabla = t.CTkTable(listadomed_frame, values=totalregistros,header_color="#567ADE", command=seleccionar_fila)  # Crear nueva tabla con los datos actualizados
        tabla.pack(expand=True, fill="both", padx=5, pady=5,side="bottom")  # Posicionar la tabla en el frame con expansión completa
        cursor.close()  # Cerrar el cursor para liberar recursos
        conexion.close()  # Cerrar la conexión para liberar recursos

ctk.set_appearance_mode("light")  # Establecer el modo de apariencia de CustomTkinter como "claro"
ctk.set_default_color_theme("blue")  # Establecer el tema de colores por defecto como "azul"

Ventana_Medicamento=ctk.CTk(fg_color="#F8F9FA")  # Crear la ventana principal con color de fondo gris claro
Ventana_Medicamento.title("Sistema de Gestión de Choferes")  # Establecer el título de la ventana
Ventana_Medicamento.geometry("1000x800")  # Establecer el tamaño de la ventana: 1000 píxeles de ancho por 800 de alto

frame_titulo=ctk.CTkFrame(Ventana_Medicamento,fg_color="#2B5CE6",corner_radius=15,height=70)  # Crear frame para el título con fondo azul, bordes redondeados y altura fija
frame_titulo.pack(padx=20,pady=15,side='top',fill="x")  # Posicionar el frame del título en la parte superior con relleno horizontal
titulo=ctk.CTkLabel(frame_titulo,text="Gestión de Lista de Choferes San Cristobal",text_color="white",font=("Segoe UI",24,"bold"))  # Crear etiqueta del título con texto blanco y fuente grande
titulo.pack(pady=20)  # Posicionar el título con espaciado vertical

frame_contenedor=ctk.CTkFrame(Ventana_Medicamento,fg_color="transparent")  # Crear frame contenedor principal con fondo transparente
frame_contenedor.pack(padx=20,pady=10,side='top',fill="both",expand=True)  # Posicionar el contenedor para que se expanda en ambas direcciones
frame_contenedor.grid_columnconfigure(0, weight=3)  # Configurar la columna 0 para que ocupe 3/4 del espacio (75%)
frame_contenedor.grid_columnconfigure(1, weight=1)  # Configurar la columna 1 para que ocupe 1/4 del espacio (25%)

frame_detalle=ctk.CTkScrollableFrame(frame_contenedor,fg_color="white",corner_radius=15,border_width=2,border_color="#E5E7EB")  # Crear frame para el formulario con fondo blanco y borde gris
frame_detalle.grid(row=0,column=0,padx=10,pady=5,sticky="nsew")  # Posicionar el frame del formulario en la primera columna con expansión completa

form_title=ctk.CTkLabel(frame_detalle,text="Información del Chofer",text_color="#1F2937",font=("Segoe UI",18,"bold"))  # Crear título del formulario con texto gris oscuro
form_title.pack(padx=20,pady=(20,10))  # Posicionar el título del formulario con espaciado

titulo_c=ctk.CTkLabel(frame_detalle,text="Fecha de Ingreso",text_color="#374151",font=("Segoe UI",12,"bold"))  # Crear etiqueta para el campo fecha de ingreso
titulo_c.pack(padx=20,pady=(15,5),anchor="w")  # Posicionar la etiqueta alineada a la izquierda
detalle_codigo=ctk.CTkEntry(frame_detalle,state="disabled",height=35,font=("Segoe UI",11),corner_radius=8)  # Crear campo de entrada para fecha, inicialmente deshabilitado
detalle_codigo.pack(padx=20,pady=(0,10),fill="x")  # Posicionar el campo con expansión horizontal

nombre_m=ctk.CTkLabel(frame_detalle,text="Nombre del Chofer",text_color="#374151",font=("Segoe UI",12,"bold"))  # Crear etiqueta para el campo nombre
nombre_m.pack(padx=20,pady=(5,5),anchor="w")  # Posicionar la etiqueta alineada a la izquierda
detalle_nombre=ctk.CTkEntry(frame_detalle,state="disabled",height=35,font=("Segoe UI",11),corner_radius=8)  # Crear campo de entrada para nombre, inicialmente deshabilitado
detalle_nombre.pack(padx=20,pady=(0,10),fill="x")  # Posicionar el campo con expansión horizontal

titulo_u=ctk.CTkLabel(frame_detalle,text="Apellido",text_color="#374151",font=("Segoe UI",12,"bold"))  # Crear etiqueta para el campo apellido
titulo_u.pack(padx=20,pady=(5,5),anchor="w")  # Posicionar la etiqueta alineada a la izquierda
detalle_presentacion=ctk.CTkEntry(frame_detalle,state="disabled",height=35,font=("Segoe UI",11),corner_radius=8)  # Crear campo de entrada para apellido, inicialmente deshabilitado
detalle_presentacion.pack(padx=20,pady=(0,10),fill="x")  # Posicionar el campo con expansión horizontal

titulo_o=ctk.CTkLabel(frame_detalle,text="Cédula de Identidad",text_color="#374151",font=("Segoe UI",12,"bold"))  # Crear etiqueta para el campo CI
titulo_o.pack(padx=20,pady=(5,5),anchor="w")  # Posicionar la etiqueta alineada a la izquierda
detalle_obs=ctk.CTkEntry(frame_detalle,state="disabled",height=35,font=("Segoe UI",11),corner_radius=8)  # Crear campo de entrada para CI, inicialmente deshabilitado
detalle_obs.pack(padx=20,pady=(0,10),fill="x")  # Posicionar el campo con expansión horizontal

titulo_l=ctk.CTkLabel(frame_detalle,text="Número de Licencia",text_color="#374151",font=("Segoe UI",12,"bold"))  # Crear etiqueta para el campo licencia
titulo_l.pack(padx=20,pady=(5,5),anchor="w")  # Posicionar la etiqueta alineada a la izquierda
detalle_licencia=ctk.CTkEntry(frame_detalle,state="disabled",height=35,font=("Segoe UI",11),corner_radius=8)  # Crear campo de entrada para licencia, inicialmente deshabilitado
detalle_licencia.pack(padx=20,pady=(0,20),fill="x")  # Posicionar el campo con expansión horizontal

titulo_fecha=ctk.CTkLabel(frame_detalle,text="Fecha de Nacimiento",text_color="#374151",font=("Segoe UI",12,"bold"))  # Crear etiqueta para el campo fecha de nacimiento
titulo_fecha.pack(padx=20,pady=(5,5),anchor="w")
detalle_fecha=ctk.CTkEntry(frame_detalle,state="disabled",height=35,font=("Segoe UI",11),corner_radius=8)  # Crear campo de entrada para fecha de nacimiento, inicialmente deshabilitado
detalle_fecha.pack(padx=20,pady=(0,10),fill="x")

estadocivil=ctk.CTkLabel(frame_detalle,text="Estado civil",text_color="#374151",font=("Segoe UI",12,"bold"))  # Crear etiqueta para el campo licencia
estadocivil.pack(padx=20,pady=(5,5),anchor="w")  # Posicionar la etiqueta alineada a la izquierda
detalle_civil=ctk.CTkEntry(frame_detalle,state="disabled",height=35,font=("Segoe UI",11),corner_radius=8)  # Crear campo de entrada para licencia, inicialmente deshabilitado
detalle_civil.pack(padx=20,pady=(0,30),fill="x")  # Posicionar el campo con expansión horizontal

titulo_telefono=ctk.CTkLabel(frame_detalle,text="Teléfono",text_color="#374151",font=("Segoe UI", 12, "bold"))  # Crear etiqueta para el campo teléfono
titulo_telefono.pack(padx=20, pady=(5, 5), anchor="w")  # Posicionar la etiqueta alineada a la izquierda
detalle_telefono=ctk.CTkEntry(frame_detalle, state="disabled", height=35, font=("Segoe UI", 11), corner_radius=8)  # Crear campo de entrada para teléfono, inicialmente deshabilitado
detalle_telefono.pack(padx=20, pady=(0, 10), fill="x")  # Posicionar el campo con expansión horizontal

titulo_direccion=ctk.CTkLabel(frame_detalle,text="Dirección",text_color="#374151",font=("Segoe UI", 12, "bold"))  # Crear etiqueta para el campo dirección
titulo_direccion.pack(padx=20, pady=(5, 5), anchor="w")  # Posicionar la etiqueta alineada a la izquierda
detalle_direccion=ctk.CTkEntry(frame_detalle, state="disabled", height=35, font=("Segoe UI", 11), corner_radius=8)  # Crear campo de entrada para dirección, inicialmente deshabilitado
detalle_direccion.pack(padx=20, pady=(0, 20), fill="x")  # Posicionar el campo con expansión horizontal

# Configurar eventos para cambio de color y navegación con Enter
def configurar_eventos_campos():
    campos = [detalle_codigo, detalle_nombre, detalle_presentacion, detalle_obs, detalle_licencia, detalle_fecha, detalle_civil, detalle_telefono, detalle_direccion]
    
    # Configurar cambio de color al escribir
    for campo in campos:
        campo.bind("<KeyRelease>", lambda event, entry=campo: cambiar_color_campo(entry))
    
    # Configurar navegación con Enter
    detalle_codigo.bind("<Return>", lambda event: navegar_enter(event, detalle_nombre))
    detalle_nombre.bind("<Return>", lambda event: navegar_enter(event, detalle_presentacion))
    detalle_presentacion.bind("<Return>", lambda event: navegar_enter(event, detalle_obs))
    detalle_obs.bind("<Return>", lambda event: navegar_enter(event, detalle_licencia))
    detalle_licencia.bind("<Return>", lambda event: navegar_enter(event, detalle_fecha))
    detalle_fecha.bind("<Return>", lambda event: navegar_enter(event, detalle_civil))
    detalle_civil.bind("<Return>", lambda event: navegar_enter(event, detalle_telefono))
    detalle_telefono.bind("<Return>", lambda event: navegar_enter(event, detalle_direccion))
    

configurar_eventos_campos()  # Llamar función para configurar eventos
                                                                                 

frame_botones=ctk.CTkFrame(frame_contenedor,fg_color="white",corner_radius=15,border_width=2,border_color="#E5E7EB")  # Crear frame para los botones con fondo blanco y borde gris
frame_botones.grid(row=0,column=1,padx=10,pady=5,sticky="nsew")  # Posicionar el frame de botones en la segunda columna

actions_title=ctk.CTkLabel(frame_botones,text="Acciones",text_color="#1F2937",font=("Segoe UI",16,"bold"))  # Crear título para el panel de acciones
actions_title.pack(padx=15,pady=(20,15))  # Posicionar el título con espaciado

boton_insertar=ctk.CTkButton(frame_botones,text="Nuevo Chofer",fg_color="#10B981",hover_color="#059669",height=40,font=("Segoe UI",12,"bold"),corner_radius=8,command=habilitar_insertar)  # Crear botón para nuevo chofer con color verde
boton_insertar.pack(padx=15,pady=8,fill="x")  # Posicionar el botón con expansión horizontal

boton_guardar_nuevo=ctk.CTkButton(frame_botones,text="Guardar",fg_color="#2B5CE6",hover_color="#1D4ED8",height=40,font=("Segoe UI",12,"bold"),corner_radius=8,command=guardar)  # Crear botón guardar con color azul
boton_guardar_nuevo.pack(padx=15,pady=8,fill="x")  # Posicionar el botón con expansión horizontal

boton_modificar=ctk.CTkButton(frame_botones,text="Actualizar",fg_color="#F59E0B",hover_color="#D97706",height=40,font=("Segoe UI",12,"bold"),corner_radius=8,command=actualizar_chofer)  # Crear botón actualizar con color naranja
boton_modificar.pack(padx=15,pady=8,fill="x")  # Posicionar el botón con expansión horizontal

boton_eliminar=ctk.CTkButton(frame_botones,text="Eliminar",fg_color="#EF4444",hover_color="#DC2626",height=40,font=("Segoe UI",12,"bold"),corner_radius=8,command=eliminar_chofer)  # Crear botón eliminar con color rojo
boton_eliminar.pack(padx=15,pady=8,fill="x")  # Posicionar el botón con expansión horizontal

boton_cancelar=ctk.CTkButton(frame_botones,text="Cancelar",fg_color="#6B7280",hover_color="#4B5563",height=40,font=("Segoe UI",12,"bold"),corner_radius=8,command=limpiar_campos)  # Crear botón cancelar con color gris
boton_cancelar.pack(padx=15,pady=8,fill="x")  # Posicionar el botón con expansión horizontal

boton_listar=ctk.CTkButton(frame_botones,text="Actualizar Lista",fg_color="#8B5CF6",hover_color="#7C3AED",height=40,font=("Segoe UI",12,"bold"),corner_radius=8,command=listar_choferes)  # Crear botón para actualizar lista con color púrpura
boton_listar.pack(padx=15,pady=(8,20),fill="x")  # Posicionar el botón con expansión horizontal

table_container = ctk.CTkScrollableFrame(Ventana_Medicamento, fg_color="white", corner_radius=15, border_width=2, border_color="#E5E7EB")  # Crear contenedor para la tabla con fondo blanco
table_container.pack(pady=15, padx=20, fill="both", expand=True)  # Posicionar el contenedor de la tabla con expansión completa

table_title=ctk.CTkLabel(table_container,text="Lista de Choferes Registrados",text_color="#1F2937",font=("Segoe UI",16,"bold"))  # Crear título para la tabla
table_title.pack(padx=20,pady=(15,10))  # Posicionar el título de la tabla

listadomed_frame = ctk.CTkFrame(table_container, fg_color="transparent")  # Crear frame para contener la tabla con fondo transparente
listadomed_frame.pack(pady=(0,15), padx=20, fill="both", expand=True)  # Posicionar el frame de la tabla con expansión completa

id_seleccionado = None  # Inicializar variable global para almacenar el ID del chofer seleccionado

listar_choferes()  # Llamar función para cargar y mostrar los choferes al iniciar la aplicación

Ventana_Medicamento.mainloop()  # Iniciar el bucle principal de la aplicación para mostrar la ventana y manejar eventos