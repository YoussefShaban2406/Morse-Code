from kivy.lang import Builder
from kivymd.app import MDApp
from kivy.core.window import Window
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton
from kivy.config import Config

Config.set('kivy', 'keyboard_mode', 'systemanddock')

class Main(MDApp):
	dialog = None
	dialog1 = None
	def build(self):
		Window.size = Window.width, Window.height
		kv_file = Builder.load_file("design.kv")
		self.theme_cls.theme_style = "Dark"
		self.theme_cls.primary_palette = "Red"
		return kv_file
	def From_morse(self):
		letters = []
		#creating a list contains letters from A --> Z
		for alpha in range(ord('A'), ord('Z')+1):
			letters.append(chr(alpha))
		letters.append("?")
		letters.append("!")
		letters.append(".")
		letters.append(",")
		letters.append(";")
		letters.append(":")
		letters.append("+")
		letters.append("-")
		letters.append("/")
		letters.append("=")
		#morse code for letters in a list 
		morse_letters = [ '.-', '-...', '-.-.', '-..', '.', '..-.', '--.',
                    '....', '..', '.---', '-.-', '.-..', '--', '-.', '---',
                    '.--.', '--.-', '.-.', '...', '-', '..-', '...-', '.--',
                    '-..-', '-.--', '--..','..--..','-.-.--' ,'.-.-.-',
                    '--..--','-.-.-.','---...','.-.-.','-....-','-..-.','-...-']
        #morse code for nums in a list
		morse_nums = [ '-----', '.----', '..---', '...--', '....-',
		'.....', '-....', '--...', '---..', '----.' ]
		#creating a list containing a numbers from 0 --> 9
		nums = [num for num in range(0, 10)]
		#get text from textfield
		result = self.root.ids.data.text
		result = result.split(" ")
		print(result)
		final_res = []
		for i in range(len(result)):
			try:
				if result[i] in morse_letters or nums:
					try:
						pos_letters = morse_letters.index(result[i])
						final_res.append(letters[pos_letters])
					except:
						pos_nums = morse_nums.index(result[i])
						final_res.append(nums[pos_nums])
			except:
				if not self.dialog1:
					self.dialog1 = MDDialog(
						text="ONLY TYPE IN ( . ) and ( - ) AND SEP WITH SPACES",)
				self.dialog1.open()
			final_res_str = ''.join(map(str,final_res))
			self.root.ids.show.text = final_res_str
		print(final_res)

	def To_morse(self):
		letters = []
		#creating a list contains letters from A --> Z
		for alpha in range(ord('A'), ord('Z')+1):
			letters.append(chr(alpha))
		letters.append("?")
		letters.append("!")
		letters.append(".")
		letters.append(",")
		letters.append(";")
		letters.append(":")
		letters.append("+")
		letters.append("-")
		letters.append("/")
		letters.append("=")

		#morse code for letters in a list 
		morse_letters = [ '.-', '-...', '-.-.', '-..', '.', '..-.', '--.','....',
						'..', '.---', '-.-', '.-..', '--', '-.', '---','.--.',
						'--.-', '.-.', '...', '-', '..-', '...-', '.--','-..-',
						'-.--', '--..','..--..','-.-.--' ,'.-.-.-','--..--','-.-.-.',
						'---...','.-.-.','-....-','-..-.','-...-']
		#morse code for nums in a list
		morse_nums = [ '-----', '.----', '..---', '...--', '....-',
		'.....', '-....', '--...', '---..', '----.' ]
		#creating a list containing a numbers from 0 --> 9
		nums = [num for num in range(0, 10)]
		#get text from textfield and put it in a list 
		result_old = self.root.ids.data.text
		result_old = list(result_old)
		#always capitalized
		result_1 = []
		for q in result_old:
			result_1.append(q.capitalize())
		#print(result_1)
		#remove spaces from the text and put it in a list
		result = [ele for ele in result_1 if ele.strip()]
		print(result)
		final_res = []
		for i in range(len(result)):
			try:
				if result[i] in letters or nums:
					try:
						pos_letters = letters.index(result[i])
						final_res.append(morse_letters[pos_letters])
					except:
						pos_nums = nums.index(int(result[i]))
						final_res.append(morse_nums[pos_nums])
			except:
				if not self.dialog:
					self.dialog = MDDialog(
					text="ONLY TYPE IN LETTERS OR NUMBERS",)
				self.dialog.open()
			final_res_str = ' '.join(map(str,final_res))
			self.root.ids.show.text = final_res_str

	def clear(self):
		self.root.ids.data.text = ""
		self.root.ids.show.text = ""
Main().run()