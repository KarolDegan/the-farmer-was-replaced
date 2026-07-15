y_last_position = 0
decrease = 0
line_size_cactus = []

while True:

    # quando só sobrar a última linha para reordenar
	if y_last_position == 31:
        if can_harvest():
            harvest()

	#posicionar drone no canto superior direito
	pos_x = get_pos_x()
	pos_y = get_pos_y()
    position = (pos_x,pos_y)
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

        last_x = 0
		while last_x != 31:

		    #lendo todos os tamanhos de cactos e colocando no dicionário com sua posição
            for i in range(get_world_size() -  last_x):
                while pos_x != 0:
                    pos_x = get_pos_x()
                    pos_y = get_pos_y()
                    position = (pos_x, pos_y)
                    dict_line_size = {}
                    central_size = measure()
                    dict_line_size[position] = central_size
                    move(West)
                
				
		
		
		
            #organizando os cactos de acordo com o tamanho por linha
		
			
				
				min_value = 10
                keys_lowest_value = []

                for key in dict_line_size:
                    value = dict_line_size[key]
                    if value < min_value:
                        min_value = value
                        keys_lowest_value = [key]
                    elif value == min_value:
                        keys_lowest_value.append(key)
				
				for key in keys_lowest_value:
					pos_x_key, pos_y_key = key
                    
                    if pos_x_key < get_pos_x():
                        while get_pos_x() != pos_x_key:
                            move(West)
                    elif pos_x_key > get_pos_x():
                        while get_pos_x() != pos_x_key:
                            move(East)

					while get_pos_x() != last_x:
						swap(West)
						move(West)
                
                pos_x = -1
				last_x +=1
			move(South)
		
		#organizando os cactos de acordo com o tamanho por coluna
		for i in range(get_world_size()):
			while pos_y != 0:
				pos_x = get_pos_x()
				pos_y = get_pos_y()
                position = (pos_x, pos_y)
				dict_line_size = {}
				central_size = measure()
				dict_line_size[position] = central_size
				move(West)

			last_y = 0
			while last_y != 31:   
				min_value = 10
                keys_lowest_value = []

                for key in dict_line_size:
                    value = dict_line_size[key]
                    if value < min_value:
                        min_value = value
                        keys_lowest_value = [key]
                    elif value == min_value:
                        keys_lowest_value.append(key)
				
				for key in keys_lowest_value:
					pos_x, pos_y = key
					while get_pos_y() != pos_y:
						move(North)
					while get_pos_y() != last_y:
						swap(South)
						move(South)
					last_y +=1
