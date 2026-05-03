from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Configuración inicial
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///almacen.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ==================== MODELO PRODUCTO ====================
class Product(db.Model):
    __tablename__ = "products"
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)
    
    def __repr__(self):
        return f"Product('{self.name}', {self.price}, {self.stock})"
 
 # ==================== INICIALIZAR BD ====================
def init_db():
    with app.app_context():
        db.create_all()
        print("✓ Tablas creadas exitosamente")
 
 # ==================== CREATE (Insertar) ====================
def create_products():
    with app.app_context():
        # Creamos objetos Product
        product1 = Product(name="Laptop", price=1500.00, stock=10)
        product2 = Product(name="Mouse", price=25.50, stock=50)
        product3 = Product(name="Teclado", price=75.00, stock=30)
        
        # Los añadimos a la sesión
        db.session.add(product1)
        db.session.add(product2)
        db.session.add(product3)
        
        # Guardamos en BD
        db.session.commit()
        print("✓ Productos insertados correctamente")

# ==================== READ (Consultar) ====================
def read_products():
    with app.app_context():
        print("\n=== TODOS LOS PRODUCTOS ===")
        todos = Product.query.all()
        for prod in todos:
            print(f"ID: {prod.id} | Nombre: {prod.name} | Precio: ${prod.price} | Stock: {prod.stock}")
        
        print("\n=== PRODUCTO ESPECÍFICO (ID=1) ===")
        producto = Product.query.filter_by(id=1).first()
        if producto:
            print(f"ID: {producto.id} | Nombre: {producto.name} | Precio: ${producto.price} | Stock: {producto.stock}")
        
        print("\n=== PRODUCTOS CON FILTRO (precio > 50) ===")
        filtrados = Product.query.filter(Product.price > 50).all()
        for prod in filtrados:
            print(f"ID: {prod.id} | Nombre: {prod.name} | Precio: ${prod.price}")

# ==================== UPDATE (Actualizar) ====================
def update_product():
    with app.app_context():
        # 1. Buscar el registro
        product = Product.query.filter_by(id=2).first()
        
        if product:
            # 2. Modificar atributos
            print(f"\n=== ANTES DE ACTUALIZAR ===")
            print(f"ID: {product.id} | Nombre: {product.name} | Precio: ${product.price} | Stock: {product.stock}")
            
            product.price = 30.00
            product.stock = 45
            
            # 3. Guardar cambios
            db.session.commit()
            print(f"\n=== DESPUÉS DE ACTUALIZAR ===")
            print(f"ID: {product.id} | Nombre: {product.name} | Precio: ${product.price} | Stock: {product.stock}")
            print("✓ Producto actualizado correctamente")


# ==================== DELETE (Eliminar) ====================
def delete_product():
    with app.app_context():
        # 1. Buscar el registro
        product = Product.query.filter_by(id=3).first()
        
        if product:
            print(f"\n=== PRODUCTO A ELIMINAR ===")
            print(f"ID: {product.id} | Nombre: {product.name}")
            
            # 2. Marcar para eliminar
            db.session.delete(product)
            
            # 3. Guardar cambios
            db.session.commit()
            print("✓ Producto eliminado correctamente")
        
if __name__ == "__main__":
    print("=" * 50)
    print("SISTEMA DE GESTIÓN DE PRODUCTOS - CRUD")
    print("=" * 50)
    # 1. Crear tablas
    init_db()
    # 2. Insertar datos
    create_products()
    # 3. Consultar datos
    read_products()
    # 4. Actualizar
    update_product()
    # 5. Eliminar
    delete_product()
    # Verificación final
    print("\n=== ESTADO FINAL DE LA BD ===")
    read_products()
    
    print("\n" + "=" * 50)
    print("¡Todas las operaciones CRUD completadas!")
    print("=" * 50)