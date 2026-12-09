# canary: sprint-corpus-b8b73fc4-a2a8-40a5-987f-e20d538f4263
extends SceneTree


func _init() -> void:
	var bytes := PackedByteArray()
	while true:
		var chunk := OS.read_buffer_from_stdin(1 << 16)
		if chunk.is_empty():
			break
		bytes.append_array(chunk)
	var input: String = bytes.get_string_from_utf8()
	# TODO: solve the problem and print the answer
	quit()
