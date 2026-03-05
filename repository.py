from models.student import Student
from models.subject import Subject
from models.Store import Store
from models.Product import Product
from utilities.utilities import write_to_json, write_to_xml

store = Store(Businessid= "12384", Name="Silver Moon Malls", DoC="2025-05-16", StoreType="Mall", Product=[
    Product(Merchant="Belle Kingsley", Product="Formal Clothes", Price="$500,000 to $1,000,000"),
    Product(Merchant="Emeth Naguib", Product="Medicine", Price="$1,000 to 1,500"),
    Product(Merchant="Iset Marwan", Product="Sparring Gear", Price="$1,000 to 10,000"),
    Product(Merchant="Corvin Bloodworth", Product="Alcoholic Drinks", Price="$5,000 to 10,000"),
    Product(Merchant="Xochana Cuezalli", Product="Ornate Pots", Price="$500 to $1,000")])
fileName = store.__class__.__name__.lower()


write_to_xml(store.as_xml(), fileName)
write_to_json(store.as_json(), fileName)