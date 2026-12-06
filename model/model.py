import os
from ultralytics import YOLO

model = YOLO(os.path.join(os.path.dirname(__file__), 'best.pt'))

def model_img_box(img_path):
    # Ищем только Person (6), Helmet (4) и Vest (7)
    results = model(img_path, conf=0.5, classes=[6, 4, 7])
    
    # Рисуем картинку с рамками
    img_box = results[0].plot()
    
    names = results[0].names
    persons = []
    helmets = []
    vests = []
    
    # Раскладываем найденные объекты по спискам
    for box in results[0].boxes:
        cls_id = int(box.cls[0])
        class_name = names[cls_id]
        coords = box.xyxy[0].tolist() # [x1, y1, x2, y2]
        
        if class_name == 'Person':
            persons.append(coords)
        elif class_name == 'Helmet':
            helmets.append(coords)
        elif class_name == 'Vest':
            vests.append(coords)
            
    result_list = []
    
    # Проверяем каждого человека
    for i, p_box in enumerate(persons):
        has_helmet = False
        has_vest = False
        
        # Проверяем, есть ли центр каски внутри рамки человека
        for h_box in helmets:
            center_x = (h_box[0] + h_box[2]) / 2
            center_y = (h_box[1] + h_box[3]) / 2
            if p_box[0] <= center_x <= p_box[2] and p_box[1] <= center_y <= p_box[3]:
                has_helmet = True
                break
                
        # Проверяем, есть ли центр жилета внутри рамки человека
        for v_box in vests:
            center_x = (v_box[0] + v_box[2]) / 2
            center_y = (v_box[1] + v_box[3]) / 2
            if p_box[0] <= center_x <= p_box[2] and p_box[1] <= center_y <= p_box[3]:
                has_vest = True
                break
                
        # Определяем тип (как на листочке у Артема)
        if has_helmet and has_vest:
            p_type = "human_ok"
        elif has_helmet and not has_vest:
            p_type = "human_with_helmet"
        elif not has_helmet and has_vest:
            p_type = "human_with_vest"
        else:
            p_type = "human_w_thout_all"
            
        # id_person пока берем просто по порядку (0, 1, 2...)
        result_list.append([i, p_type])
        
    # Возвращаем картинку и список с типами
    return [img_box, result_list]