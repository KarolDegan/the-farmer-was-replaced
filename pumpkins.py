list_dead_pumpkins = []
harvest()
while True:
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			position = (get_pos_x(), get_pos_y())
			enity_type = get_entity_type()
			if list_dead_pumpkins == []:
				if enity_type == Entities.Dead_Pumpkin:
					list_dead_pumpkins.append(position)
				elif enity_type  not in (Entities.Pumpkin, None):
					harvest()
					if enity_type == Grounds.Grassland:
						till()					
				
				
				plant(Entities.Pumpkin)
			else:
				if position in list_dead_pumpkins:
					if enity_type != Entities.Dead_Pumpkin:
						list_dead_pumpkins.remove(position)
						if list_dead_pumpkins == []:
							harvest()
							
					else:
						plant(Entities.Pumpkin)
										
				elif enity_type  == Entities.Dead_Pumpkin:
					list_dead_pumpkins.append(position)
					plant(Entities.Pumpkin)
				elif enity_type == None:
					plant(Entities.Pumpkin)					
					
					
							 
			
			move(East)
		move(North)