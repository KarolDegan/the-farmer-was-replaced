power = num_items(Items.Power)
found = True

while power < 3000:

	if found == True:
		target = 15
		cont = 0
		found = False
		for i in range(get_world_size()):
			for j in range(get_world_size()):
				if can_harvest():
					harvest()
				if get_ground_type() == Grounds.Grassland:
					till()
				plant(Entities.Sunflower)
				move(South)
			move(West)
	
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if can_harvest() and measure() == target:
				harvest()
				plant(Entities.Sunflower)
				for k in range(cont + 1):
					new_measure = measure()
					if new_measure in (target, target + cont):
        				found = True
        				break
			move(South)
		move(West)
	
	target -= 1
	cont+=1
	power = num_items(Items.Power)

	
		

	
	