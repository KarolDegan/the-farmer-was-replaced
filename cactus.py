y_last_position = 0
decrease = 0
line_size_cactus = []
while True:
	if y_last_position == 31:
		if can_harvest():
			harvest()
	#posicionar drone no canto superior direito
	pos_x = get_pos_x()
	pos_y = get_pos_y()
	while pos_y != 31:
		move(North)
		pos_y = get_pos_y()
	while pos_x != 31:
		move(East)
		pos_x = get_pos_x()

	#povoação de cactos
	first_entity_type = get_entity_type()
	if first_entity_type != Entities.Cactus:
		for i in range(get_world_size()):
			for j in range(get_world_size()):
				if can_harvest() and get_entity_type() != Entities.Cactus:
					harvest()
				if get_ground_type() != Grounds.Soil:
					till()
				plant(Entities.Cactus)
				move(West)
			move(South)
	# colhendo cactos organizados
	
	#verificação tamanho de cactos vizinhos
	else:
		for i in range(get_world_size()-decrease):

			

			for j in range(get_world_size()):
				
				pos_x = get_pos_x()
				pos_y = get_pos_y()

				

				central_size = measure()

				if y_last_position == pos_y:
					line_size_cactus.append(central_size)
					
				south_size = 0
				west_size = 0
				
				if pos_y != 0:
					move(South)
					south_size = measure()
					move(North)
				else:
					south_size = -1
				
				if pos_x != 0:
					move(West)
					west_size = measure()
					move(East)
				else:
					west_size = -1

				
				# mudar cactos de posição

				if west_size > central_size:
					swap(West)
				if south_size > central_size:
					swap(South)
				
				move(West)

			if line_size_cactus != []:
				for i in range(len(line_size_cactus)-1):
					if line_size_cactus [i] >= line_size_cactus [i+1]:
						is_sorted = True
					else:
						is_sorted = False
						break
				if is_sorted:
					
					y_last_position += 1
					decrease = y_last_position -1

					line_size_cactus = []
					while pos_y != 31:
						pos_y = get_pos_y()
						move(North)
			move(South)

		
		
			

		

