# canary: sprint-corpus-7d61fa6d-ab58-422b-9be0-eb88b114c9c7
extends SceneTree


func _init() -> void:
	var input_lines: PackedStringArray = PackedStringArray()
	while true:
		var line: String = OS.read_string_from_stdin(1 << 20)
		if line.is_empty():
			break
		input_lines.append(line)
	var input: String = "".join(input_lines)
	# TODO: solve the problem and print the answer
	quit()
