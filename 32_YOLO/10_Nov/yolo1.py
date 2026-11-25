from ultralytics import YOLO
import numpy

model = YOLO('yolov8n.pt','v8')

detection_output = model.predict(source= r'C:\Users\Test\Python_NIT\32_YOLO\10_Nov\business-people-working-in-a-busy-open-plan-office.webp' , conf = 0.25,save = True)

print(detection_output)