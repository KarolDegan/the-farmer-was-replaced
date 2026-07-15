dict = {}
while True:

	
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if can_harvest():
				harvest()				
			if get_ground_type() == Grounds.Soil:
				plant(Entities.Carrot)

			#extraio as informações
			current_position = (get_pos_x(),get_pos_y())
			companion, fancy_position = get_companion()
			if fancy_position not in dict:
				dict[fancy_position] = companion
			
			

			#estou em alguma posição chave?
			
			if current_position in dict:
				if can_harvest():
					harvest()
					
					if (get_ground_type() == Grounds.Grassland) == (dict[current_position] == Entities.Carrot):
						till()
					if dict[current_position] != Entities.Grass:
						plant(dict[current_position])
					else:
						use_item(Items.Fertilizer)
									


				
			move(North)
		move(West)