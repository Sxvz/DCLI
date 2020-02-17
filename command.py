
class Command:

	def __init__(self, cid, owner, function, description):
		if type(cid) != str or len(cid) > 20:
			raise ValueError("cid must be a string with len <= 20")
		self.cid = cid
		self.owner = owner
		self.function = function
		self.description = description

	def call(self, params):
		if len(params) == 0:
			response = self.function()
		elif len(params) == 1:
			response = self.function(params[0])
		else:
			response = self.function(params)
		return response

	def __repr__(self):
		repr = self.cid + "\t- "
		repr += self.description
		return repr
