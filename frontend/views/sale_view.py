import customtkinter as ctk
from tkinter import messagebox

from frontend.services.sale_service import SaleService
from frontend.services.customer_service import CustomerService
from frontend.services.product_service import ProductService
from frontend.config import COLORS


class SaleView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(0, weight=1)

        self.cart_items = []
        self.selected_customer = None
        self.selected_product = None

        # Panel izquierdo: generación de venta
        # Panel desplazable para que todos los controles sigan accesibles
        # incluso con ventanas de baja altura.
        self.checkout_frame = ctk.CTkScrollableFrame(
            self, corner_radius=10, fg_color="transparent"
        )
        self.checkout_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(
            self.checkout_frame,
            text="Nueva Venta",
            font=ctk.CTkFont(size=18, weight="bold"),
        ).pack(padx=16, pady=(16, 10))

        # Requerimiento A: búsqueda y fijación del cliente por email
        ctk.CTkLabel(self.checkout_frame, text="Cliente (buscar por email)").pack(
            anchor="w", padx=16, pady=(4, 2)
        )
        customer_search_row = ctk.CTkFrame(self.checkout_frame, fg_color="transparent")
        customer_search_row.pack(fill="x", padx=16, pady=3)
        customer_search_row.grid_columnconfigure(0, weight=1)

        self.txt_customer_email = ctk.CTkEntry(
            customer_search_row, placeholder_text="correo@ejemplo.com"
        )
        self.txt_customer_email.grid(row=0, column=0, sticky="ew", padx=(0, 6))
        self.txt_customer_email.bind("<Return>", self._on_customer_enter)

        self.btn_search_customer = ctk.CTkButton(
            customer_search_row, text="Buscar", width=78, command=self.search_customer
        )
        self.btn_search_customer.grid(row=0, column=1)

        self.customer_info_frame = ctk.CTkFrame(
            self.checkout_frame, corner_radius=8, fg_color=COLORS["bg_card"]
        )
        self.customer_info_frame.pack(fill="x", padx=16, pady=(3, 8))
        self.lbl_customer_info = ctk.CTkLabel(
            self.customer_info_frame,
            text="Cliente sin seleccionar",
            justify="left",
            anchor="w",
            wraplength=270,
        )
        self.lbl_customer_info.pack(fill="x", padx=10, pady=8)

        self.lbl_customer_status = ctk.CTkLabel(
            self.checkout_frame, text="", anchor="w", wraplength=300
        )
        self.lbl_customer_status.pack(fill="x", padx=16, pady=(0, 5))

        # Requerimiento B: búsqueda parcial de productos
        ctk.CTkLabel(self.checkout_frame, text="Producto (buscar por nombre)").pack(
            anchor="w", padx=16, pady=(5, 2)
        )
        product_search_row = ctk.CTkFrame(self.checkout_frame, fg_color="transparent")
        product_search_row.pack(fill="x", padx=16, pady=3)
        product_search_row.grid_columnconfigure(0, weight=1)

        self.txt_product_search = ctk.CTkEntry(
            product_search_row, placeholder_text="Escribí parte del nombre"
        )
        self.txt_product_search.grid(row=0, column=0, sticky="ew", padx=(0, 6))
        self.txt_product_search.bind("<Return>", self._on_product_enter)

        self.btn_search_product = ctk.CTkButton(
            product_search_row, text="Buscar", width=78, command=self.search_products
        )
        self.btn_search_product.grid(row=0, column=1)

        self.product_results_frame = ctk.CTkScrollableFrame(
            self.checkout_frame, height=105, label_text="Resultados"
        )
        self.product_results_frame.pack(fill="x", padx=16, pady=(3, 5))

        self.product_info_frame = ctk.CTkFrame(
            self.checkout_frame, corner_radius=8, fg_color=COLORS["bg_card"]
        )
        self.product_info_frame.pack(fill="x", padx=16, pady=3)
        self.lbl_product_info = ctk.CTkLabel(
            self.product_info_frame,
            text="Ningún producto seleccionado",
            justify="left",
            anchor="w",
            wraplength=270,
        )
        self.lbl_product_info.pack(fill="x", padx=10, pady=8)

        self.lbl_product_status = ctk.CTkLabel(
            self.checkout_frame, text="", anchor="w", wraplength=300
        )
        self.lbl_product_status.pack(fill="x", padx=16, pady=(0, 3))

        self.txt_qty = ctk.CTkEntry(
            self.checkout_frame, placeholder_text="Cantidad", state="disabled"
        )
        self.txt_qty.pack(padx=16, pady=5, fill="x")

        self.btn_add = ctk.CTkButton(
            self.checkout_frame,
            text="Agregar al Carrito",
            command=self.add_to_cart,
            fg_color=COLORS["info"],
            state="disabled",
        )
        self.btn_add.pack(padx=16, pady=6, fill="x")

        self.cart_box = ctk.CTkTextbox(self.checkout_frame, height=100)
        self.cart_box.pack(padx=16, pady=5, fill="both", expand=True)

        # El botón se muestra únicamente cuando el carrito contiene productos.
        # Se ubica entre la lista del carrito y el total.
        self.btn_clear_cart = ctk.CTkButton(
            self.checkout_frame,
            text="Limpiar carrito",
            command=self.clear_cart,
            fg_color=COLORS["status_err"],
            hover_color=COLORS.get("status_err_hover", COLORS["status_err"]),
        )
        # No se empaqueta inicialmente: el carrito comienza vacío.

        self.lbl_total = ctk.CTkLabel(
            self.checkout_frame,
            text="Total: $0.00",
            font=ctk.CTkFont(size=16, weight="bold"),
        )
        self.lbl_total.pack(padx=16, pady=5)

        self.btn_process = ctk.CTkButton(
            self.checkout_frame,
            text="Confirmar Venta",
            command=self.process_sale,
            fg_color=COLORS["success"],
        )
        self.btn_process.pack(padx=16, pady=(4, 14), fill="x")

        # Panel derecho: historial
        self.history_frame = ctk.CTkFrame(self, corner_radius=10)
        self.history_frame.grid(row=0, column=1, padx=(0, 15), pady=15, sticky="nsew")

        ctk.CTkLabel(
            self.history_frame,
            text="Registro de Ventas",
            font=ctk.CTkFont(size=20, weight="bold"),
        ).pack(anchor="w", padx=15, pady=15)

        self.scroll = ctk.CTkScrollableFrame(self.history_frame)
        self.scroll.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.load_sales_history()

    def _on_customer_enter(self, _event):
        self.search_customer()
        return "break"

    def _on_product_enter(self, _event):
        self.search_products()
        return "break"

    def search_customer(self):
        email = self.txt_customer_email.get().strip()
        # Invalidar la selección anterior: nunca se confirma una búsqueda fallida.
        self.selected_customer = None
        self.lbl_customer_info.configure(text="Cliente sin seleccionar")
        self.lbl_customer_status.configure(text="", text_color=COLORS["muted_text"])

        if not email:
            self.lbl_customer_status.configure(
                text="Ingresá el email del cliente.", text_color=COLORS["status_err"]
            )
            return

        customer, error = CustomerService.search_by_email(email)
        if error:
            self.lbl_customer_status.configure(
                text=error, text_color=COLORS["status_err"]
            )
            return

        self.selected_customer = customer
        self.lbl_customer_info.configure(
            text=(
                f"✓ CLIENTE FIJADO\n"
                f"ID: {customer['id']}\n"
                f"Nombre: {customer['name']}\n"
                f"Teléfono: {customer.get('phone') or 'No informado'}"
            )
        )
        self.lbl_customer_status.configure(
            text="Cliente identificado correctamente.",
            text_color=COLORS["status_ok"],
        )

    def search_products(self):
        term = self.txt_product_search.get().strip()
        self.selected_product = None
        self._clear_product_results()
        self.lbl_product_info.configure(text="Ningún producto seleccionado")
        self.lbl_product_status.configure(text="", text_color=COLORS["muted_text"])
        self.txt_qty.configure(state="normal")
        self.txt_qty.delete(0, "end")
        self.txt_qty.configure(state="disabled")
        self.btn_add.configure(state="disabled")

        if not term:
            self.lbl_product_status.configure(
                text="Ingresá el nombre o parte del nombre del producto.",
                text_color=COLORS["status_err"],
            )
            return

        products, error = ProductService.search_by_name(term)
        if error:
            self.lbl_product_status.configure(
                text=error, text_color=COLORS["status_err"]
            )
            return

        if not products:
            self.lbl_product_status.configure(
                text="No se encontraron productos con ese nombre.",
                text_color=COLORS["status_err"],
            )
            return

        if len(products) == 1:
            self.select_product(products[0])
            return

        self.lbl_product_status.configure(
            text=f"Se encontraron {len(products)} productos. Elegí uno:",
            text_color=COLORS["muted_text"],
        )
        for product in products:
            stock_text = (
                f"Stock: {product['stock']}"
                if product["stock"] > 0
                else "SIN STOCK"
            )
            label = (
                f"#{product['id']} · {product['name']}  "
                f"${product['price']:.2f} · {stock_text}"
            )
            button = ctk.CTkButton(
                self.product_results_frame,
                text=label,
                anchor="w",
                command=lambda item=product: self.select_product(item),
                fg_color=COLORS["primary"],
            )
            button.pack(fill="x", padx=3, pady=3)

    def _clear_product_results(self):
        for widget in self.product_results_frame.winfo_children():
            widget.destroy()

    def select_product(self, product):
        self._clear_product_results()
        self.selected_product = product
        self.lbl_product_info.configure(
            text=(
                f"PRODUCTO SELECCIONADO\n"
                f"ID: {product['id']}\n"
                f"Nombre: {product['name']}\n"
                f"Precio unitario: ${product['price']:.2f}\n"
                f"Stock disponible: {product['stock']}"
            )
        )
        if product["stock"] <= 0:
            self.lbl_product_status.configure(
                text="Este producto no tiene stock disponible.",
                text_color=COLORS["status_err"],
            )
            self.txt_qty.configure(state="disabled")
            self.btn_add.configure(state="disabled")
            return

        self.lbl_product_status.configure(
            text="Producto fijado. Podés ingresar la cantidad.",
            text_color=COLORS["status_ok"],
        )
        self.txt_qty.configure(state="normal")
        self.btn_add.configure(state="normal")
        self.txt_qty.focus_set()

    def add_to_cart(self):
        if not self.selected_product:
            messagebox.showwarning("Atención", "Primero buscá y seleccioná un producto.")
            return

        qty_str = self.txt_qty.get().strip()
        if not qty_str.isdigit() or int(qty_str) <= 0:
            messagebox.showwarning("Atención", "Ingresá una cantidad entera mayor que cero.")
            return
        quantity = int(qty_str)

        # Releer el producto en la API para validar el stock real inmediatamente
        # antes de incorporarlo al carrito.
        current_product, error = ProductService.get_by_id(self.selected_product["id"])
        if error or not current_product:
            self.lbl_product_status.configure(
                text=error or "No se pudo actualizar el producto.",
                text_color=COLORS["status_err"],
            )
            return

        already_in_cart = sum(
            item["quantity"]
            for item in self.cart_items
            if item["product_id"] == current_product["id"]
        )
        available_for_this_sale = current_product["stock"] - already_in_cart

        if quantity > available_for_this_sale:
            self.lbl_product_status.configure(
                text=(
                    f"Stock insuficiente. Disponible para esta venta: "
                    f"{max(available_for_this_sale, 0)}."
                ),
                text_color=COLORS["status_err"],
            )
            self.select_product(current_product)
            return

        existing = next(
            (item for item in self.cart_items if item["product_id"] == current_product["id"]),
            None,
        )
        if existing:
            existing["quantity"] += quantity
            existing["price"] = current_product["price"]
            existing["subtotal"] = existing["quantity"] * current_product["price"]
        else:
            self.cart_items.append(
                {
                    "product_id": current_product["id"],
                    "name": current_product["name"],
                    "quantity": quantity,
                    "price": current_product["price"],
                    "subtotal": current_product["price"] * quantity,
                }
            )

        self.update_cart_display()
        self.txt_qty.delete(0, "end")
        self.selected_product = None
        self.lbl_product_info.configure(text="Ningún producto seleccionado")
        self.lbl_product_status.configure(
            text="Producto agregado al carrito.",
            text_color=COLORS["status_ok"],
        )
        self.txt_qty.configure(state="disabled")
        self.btn_add.configure(state="disabled")

    def update_cart_display(self):
        self.cart_box.delete("1.0", "end")
        total = 0.0
        for item in self.cart_items:
            self.cart_box.insert(
                "end",
                f"#{item['product_id']} {item['name']} x{item['quantity']} "
                f"= ${item['subtotal']:.2f}\n",
            )
            total += item["subtotal"]
        self.lbl_total.configure(text=f"Total: ${total:.2f}")

        # Mostrar u ocultar el botón según el contenido actual del carrito.
        if self.cart_items:
            if not self.btn_clear_cart.winfo_manager():
                self.btn_clear_cart.pack(
                    padx=16, pady=(2, 5), fill="x", before=self.lbl_total
                )
        else:
            self.btn_clear_cart.pack_forget()

    def clear_cart(self):
        """Vacía únicamente el carrito; no modifica el stock de productos."""
        self.cart_items.clear()
        self.update_cart_display()

    def process_sale(self):
        if not self.selected_customer or not self.cart_items:
            messagebox.showwarning(
                "Atención",
                "Buscá y fijá un cliente por email y agregá al menos un producto.",
            )
            return

        customer_id = self.selected_customer["id"]
        items_payload = [
            {"product_id": item["product_id"], "quantity": item["quantity"]}
            for item in self.cart_items
        ]

        ok, error = SaleService.create_sale(customer_id, items_payload)
        if not ok:
            messagebox.showerror("Error", error or "No se pudo procesar la venta.")
            return

        messagebox.showinfo("Éxito", "Venta procesada con éxito.")
        self.cart_items.clear()
        self.update_cart_display()
        self.selected_product = None
        self.txt_qty.configure(state="disabled")
        self.btn_add.configure(state="disabled")
        self.lbl_product_info.configure(text="Ningún producto seleccionado")
        self.lbl_product_status.configure(text="")
        self.load_sales_history()

    def load_sales_history(self):
        for widget in self.scroll.winfo_children():
            widget.destroy()

        sales, error = SaleService.get_all()
        if error:
            ctk.CTkLabel(
                self.scroll, text=error, text_color=COLORS["status_err"]
            ).pack(pady=10)
            return
        if not sales:
            ctk.CTkLabel(
                self.scroll,
                text="Todavía no hay ventas registradas.",
                text_color=COLORS["muted_text"],
            ).pack(pady=15)
            return

        for sale in sales:
            card = ctk.CTkFrame(
                self.scroll, corner_radius=8, fg_color=COLORS["bg_card"]
            )
            card.pack(fill="x", padx=5, pady=5)

            ctk.CTkLabel(
                card,
                text=(
                    f"Venta #{sale['id']} | Cliente: {sale['customer_name']} | "
                    f"Fecha: {sale['date']} | Total: ${sale['total']:.2f}"
                ),
                font=ctk.CTkFont(size=13, weight="bold"),
                anchor="w",
                wraplength=650,
            ).pack(anchor="w", padx=10, pady=(8, 4))

            details = " | ".join(
                f"{item['product_name']} (x{item['quantity']} a ${item['unit_price']:.2f})"
                for item in sale["items"]
            )
            ctk.CTkLabel(
                card,
                text=f"Detalle: {details}",
                text_color=COLORS["muted_text"],
                font=ctk.CTkFont(size=12),
                anchor="w",
                wraplength=650,
            ).pack(anchor="w", padx=10, pady=(0, 8))

    def refresh(self):
        """Actualiza el historial al volver a abrir la sección Ventas."""
        self.load_sales_history()
