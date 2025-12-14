import sys
import os

# Add parent directory to path to allow imports from backend package
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.database import SessionLocal, engine, Base
from backend import models

# Create tables if not exist
Base.metadata.drop_all(bind=engine) # Drop to apply schema changes
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Check if data exists
if db.query(models.Car).count() == 0:
    cars = [
        models.Car(
            make='Maruti Suzuki',
            model='Dzire',
            year=2024,
            daily_rate=3000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Maruti_Suzuki_Dzire_VXi_VVT_(front).JPG',
            mileage=22,
            category='Standard'
        ),
        models.Car(
            make='Hyundai',
            model='Aura',
            year=2024,
            daily_rate=3000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/2020_Hyundai_Aura_Front.png',
            mileage=20,
            category='Standard'
        ),
        models.Car(
            make='Honda',
            model='Amaze',
            year=2024,
            daily_rate=3200.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Honda_Amaze_front_view.jpg',
            mileage=19,
            category='Standard'
        ),
        models.Car(
            make='Maruti Suzuki',
            model='WagonR',
            year=2024,
            daily_rate=2500.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Maruti_Suzuki_-_WagonR_LXi_(front).JPG',
            mileage=24,
            category='Standard'
        ),
        models.Car(
            make='Maruti Suzuki',
            model='Swift',
            year=2024,
            daily_rate=2800.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Suzuki_Swift_front.jpg',
            mileage=22,
            category='Standard'
        ),
        models.Car(
            make='Toyota',
            model='Innova Crysta',
            year=2024,
            daily_rate=6500.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Toyota_Innova_Crysta_2.4_Z_front_right.jpg',
            mileage=12,
            category='Standard'
        ),
        models.Car(
            make='Maruti Suzuki',
            model='Ertiga',
            year=2024,
            daily_rate=5000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/2019_Suzuki_Ertiga_GX_(Indonesia)_front_view.jpg',
            mileage=20,
            category='Standard'
        ),
        models.Car(
            make='Kia',
            model='Carens',
            year=2024,
            daily_rate=5500.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/2022_Kia_Carens_1.4_(India)_front_view_01.jpg',
            mileage=16,
            category='Standard'
        ),
        models.Car(
            make='Renault',
            model='Triber',
            year=2024,
            daily_rate=3500.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Renault_Triber_(front_view).png',
            mileage=19,
            category='Standard'
        ),
        models.Car(
            make='Hyundai',
            model='Creta',
            year=2024,
            daily_rate=6000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/2021_Hyundai_Creta_SX(O)_CRDi_(India)_front_view.jpg',
            mileage=17,
            category='Standard'
        ),
        # Luxury Cars
        models.Car(
            make='Mercedes-Benz',
            model='E-Class',
            year=2024,
            daily_rate=9000.0,
            available=True,
            image_url='https://cdn-s3.autocarindia.com/Mercedes/e-class/OP706371.jpg?w=640&q=75',
            mileage=14,
            category='Luxury'
        ),
        models.Car(
            make='BMW',
            model='5 Series',
            year=2024,
            daily_rate=9500.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/BMW_5_Series_G31_(front).jpg',
            mileage=14,
            category='Luxury'
        ),
        models.Car(
            make='Audi',
            model='A6',
            year=2024,
            daily_rate=8500.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Audi_A6_C6_front_20090329.jpg',
            mileage=14,
            category='Luxury'
        ),
        models.Car(
            make='Toyota',
            model='Fortuner',
            year=2024,
            daily_rate=8000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Toyota_Fortuner_(first_generation)_(front),_Serdang.jpg',
            mileage=10,
            category='Luxury'
        ),
        models.Car(
            make='Land Rover',
            model='Range Rover',
            year=2024,
            daily_rate=15000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/2022_Land_Rover_Range_Rover_front.png',
            mileage=8,
            category='Luxury'
        ),
        models.Car(
            make='Toyota',
            model='Vellfire',
            year=2024,
            daily_rate=14000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/2018_Toyota_Vellfire_(Front).jpg',
            mileage=12,
            category='Luxury'
        ),
        models.Car(
            make='Mercedes-Benz',
            model='S-Class',
            year=2024,
            daily_rate=15000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Mercedes-Benz_S_500_(W222)_front_view.jpg',
            mileage=10,
            category='Luxury'
        ),
        models.Car(
            make='BMW',
            model='7 Series',
            year=2024,
            daily_rate=14500.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/BMW_7Series_Front_(right).jpg',
            mileage=10,
            category='Luxury'
        ),
        models.Car(
            make='Jaguar',
            model='XF',
            year=2024,
            daily_rate=10000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/Jaguar_XF_Front-view2.JPG',
            mileage=12,
            category='Luxury'
        ),
        models.Car(
            make='Porsche',
            model='Cayenne',
            year=2024,
            daily_rate=13000.0,
            available=True,
            image_url='https://commons.wikimedia.org/wiki/Special:FilePath/2018_Porsche_Cayenne_front_4.2.18.jpg',
            mileage=9,
            category='Luxury'
        ),
    ]
    db.add_all(cars)
    db.commit()
    print("Database seeded!")
else:
    print("Database already seeded.")

db.close()
