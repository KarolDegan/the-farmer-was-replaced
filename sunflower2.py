power = num_items(Items.Power)
whille power < 6000: 
    for i in range(get_world_size()):
                for j in range(get_world_size()):
                    if can_harvest():
                        harvest()
                    if get_ground_type() == Grounds.Grassland:
                        till()
                    plant(Entities.Sunflower)
                    move(South)
                move(West)
    power = num_items(Items.Power)