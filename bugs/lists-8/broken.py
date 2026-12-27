def pack_boxes(weights, limit):
    boxes = []
    box = []
    load = 0
    for weight in weights:
        if load + weight >= limit:
            boxes.append(box)
            box = []
            load = 0
        box.append(weight)
        load += weight
    if box:
        boxes.append(box)
    return boxes
