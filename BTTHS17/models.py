from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base, engine

package_truck = Table(
    'package_truck',
    Base.metadata,
    Column('package_id', Integer, ForeignKey('warehouses_packages.id'), primary_key=True),
    Column('truck_id', Integer, ForeignKey('shipping_trucks.id'), primary_key=True)
)

class Warehouse(Base):
    __tablename__ = 'warehouses'

    id = Column(Integer, primary_key=True, autoincrement=True)
    warehouse_name = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)

    # Quan he 1-N: Mot nha kho co nhieu kien hang
    packages = relationship("Package", back_populates="warehouse")

class Package(Base):
    __tablename__ = 'warehouses_packages'

    id = Column(Integer, primary_key=True, autoincrement=True)
    package_code = Column(String(100), unique=True, nullable=False)
    weight = Column(Float, nullable=False)
    warehouse_id = Column(Integer, ForeignKey('warehouses.id'), nullable=False)
    warehouse = relationship("Warehouse", back_populates="packages")
    waybill = relationship("Waybill", back_populates="package", uselist=False)

    trucks = relationship("Truck", secondary=package_truck, back_populates="packages")


class Waybill(Base):
    __tablename__ = 'shipping_waybills'

    id = Column(Integer, primary_key=True, autoincrement=True)
    tracking_number = Column(String(100), unique=True, nullable=False)
    shipping_status = Column(String(50), nullable=False)

    package_id = Column(Integer, ForeignKey('warehouses_packages.id'), unique=True, nullable=False)
    package = relationship("Package", back_populates="waybill")


class Truck(Base):
    __tablename__ = 'shipping_trucks'

    id = Column(Integer, primary_key=True, autoincrement=True)
    license_plate = Column(String(50), unique=True, nullable=False)

    packages = relationship("Package", secondary=package_truck, back_populates="trucks")

if __name__ == "__main__":
    print("Dang khoi tao cac bang du lieu tren MySQL...")
    try:
        Base.metadata.create_all(engine)
        print("Khởi tạo các bảng thành công")
    except Exception as e:
        print(f"Có lỗi xảy ra khi tạo bảng {e}") 