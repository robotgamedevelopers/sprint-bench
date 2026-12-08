# canary: sprint-corpus-66b109cc-ddf3-44da-98b4-c4c65cc26cac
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
