# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define n = Character("Nicolas", color="#a7cd90")
define h = Character("Hutch", color="#bb9470")
define k = Character("Kernel", color="#e6a1ff")
define f = Character("Fishbone", color="#71a299")
define v = Character("???", color="#aaaaaa")

# Variables
default relationship_hutch = 0
default relationship_kernel = 0
default relationship_fishbone = 0
default hallway_airport = 0
default walking_choice = 0

default asked_place = False
default asked_axe = False
default asked_time = False
default asked_antennae = False
default escalator = False
default hallways = False
default k_ask_name = False
default k_ask_time = False
default k_ask_glasses = False
default k_ask_hutch = False
default fasked_kern = False
default fasked_talk = False
default fasked_time= False



# The game starts here.
image n tired = "nicolas_tired.png"
image n surprise = "nicolas_surprise.png"
image n sigh = "nicolas_sigh.png"

image h casual = "hutch_casual.png"
image h smirk = "hutch_smirk.png"
image h silly = "hutch_silly.png"
image h serious = "hutch_serious.png"

image k happy = "kernel_happy.png"
image k excited = "kernel_excited.png"
image k casual = "kernel_casual.png"

image f casual = "fishbone_casual.png"
image f bored = "fishbone_bored.png"
image f talk = "fishbone_happy.png"


label start:
    play music "audio/ambience.mp3"

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg_busy_airport
    "It's quiet, almost peaceful here. Most people would rather not be spending their nights at the airport, after all."
    "Especially not one this far out of town."
    "As fate would have it, it was unfortunately the only option you had if you wanted to make it back home in time for work."

    show n tired at left

    n "Ugh... It should be illegal to have flights this early."

    n "Three hours of sleep. Two cups of coffee. One tragically overpriced airport sandwich."
    show n sigh at left
    n "Ugh. My internal organs are unionizing."

    show n tired at center

    n "Just need to find my gate, get on that plane, and pass out for six hours..."

    show n sigh at center
    n "Or hallucinate myself into unconsciousness. Honestly, either’s fine."

    scene bg_empty_airport
    play sound "audio/suitcase.mp3" 
    "The sound of the rolling wheels of your suitcase echo as you meander through the halls."
    stop sound fadeout 3.0
    "The few weary stragglers still up at this time pay you no mind, their faces blurring together in the weight of your exhaustion."

    show n sigh at left

    n "Okay... Gate C12 should be right past here. Or was it C21?"

    "You look up at the monitors displaying the departures and arrivals."
    hide n

    "...Or rather, they should be. All you see is your reflection, tired eyes and all, staring exhaustedly back at you from the black screen."

    show n tired at left
    n "..."
    show n sigh at left
    n "Okay, it's no big deal. I'll just head back to security and ask for directions."
    show n tired at left
    "You move past the TSA checkpoint,though no one checks your ID."
    "Actually, there’s no one there at all."

    pause(0.5)

    show n surprise at center

    n "...Wait, where is everyone?"
    show n tired at center
    n "..."
    show n sigh at center
    n "Okay... maybe everyone’s just at their gates. Or maybe I took a wrong turn."

    hide n
    "You walk further down the corridor. The advertisements are slightly outdated."
    "One of them is for a “brand new” smartphone released four years ago."
    play sound "audio/radiohum.mp3"
    "The flight info screens glitch and shimmer for a moment, a brief moment of hope..."
    stop sound fadeout 3.0
    "...then go completely black."

    menu:
        "Follow the signs to Gate C12.":
            "You find a sign. It points forward. Then down. Then up. None of those directions make sense."
        "Look for someone to ask.":
            "You shout. No one answers. Only the low hum of industrial vents and flickering lights."
        "Sit down and collect yourself.":
            "The bench is cold. Too cold. The longer you sit, the more distant the terminal seems. Like it’s sliding backward, away from you."
            "You decide to stand back up."
    
    "A static-laced announcement cuts in."
    play sound "audio/radioloud.mp3"
    v "…final boarding call for gate... ███████████ ... all remaining passengers please proceed..."
    stop sound fadeout 3.0
    
    show n surprise at center
    n "...That didn't sound right."
    hide n
    jump walking_choice
    
label walking_choice:
    menu:
        "Continue walking.":
            if walking_choice < 1:
                play sound "audio/footsteps.mp3"
                "You keep walking. And walking. Past gates that never come."
                stop sound fadeout 3.0
                "Each hallway seems to stretch a little longer than it should."
                "You turn a corner, and find yourself in the same place you were five minutes ago."
                show n surprise at center
                n "Did I... loop?"
                show n sigh at center
                n "Nah. Just tired. Just stressed."
                hide n
                "The moving walkway isn’t running, but it hums faintly, like it’s trying to turn on."
                "One of the trash bins is labeled in a language you don’t recognize."
                $ walking_choice += 1
                jump walking_choice
            elif 1 <= walking_choice <= 2:
                $ walking_choice += 1
                "The hallways seem to stretch endlessly. They seem to distort around you."
                "When you turn around, nothing looks the same as it did before."
                jump walking_choice
            else:
                jump voided_ending
        "Try opening doors.":
            show n surprise at center
            n "Okay, nope. Not normal."
            hide n
            "You try a side door labeled STAFF ONLY."
            "It opens too easily."
            play sound "audio/dooropen.mp3"
            "The door opens with a soft click and swings inward."
            "A plain, gray hallway stretches ahead. Tiled floors, exposed pipes, an air of stagnant oppression that begins to press down on your shoulders."
            "The kind of space no traveler ever thinks about. Not public, not private. Just… in-between."
            jump continue_airport
        "Give up." if 1 <= walking_choice <= 2:
            jump voided_ending
label continue_airport:  
        show n tired at center
        n "Maybe there’s someone inside..."
        hide n
        "The hallway smells like burnt toast."
        "You pass stacks of folded chairs, a mop bucket, a vending machine filled only with black coffee cans, all labeled in a language you swear is upside-down."
        "You take another step."
        play sound "audio/doorclose.mp3"
        "The door swings shut behind you."
        play sound "audio/doorlock.mp3"
        "Click."
        "It locks."
        show n sigh at center
        n "...Of course."
        hide n
        "You try the door behind you. No knob. No hinges. Just a blank wall."
        "Another hallway opens to your left. You walk. And then you walk more."
        "Every hallway leads to another hallway."
        "Each turn feels like a loop, but never quite the same loop."
        show n surprise at center
        n "Where the hell am I?!"
        hide n
        play sound "audio/dooropen.mp3"
        "You try another door. You open it..."

        scene bg_hotel
        stop music fadeout 3.0
        play music "audio/basement.mp3"

        "...and stepped into the hallway of a hotel."
        "You strain your ears. A low droning hum. No music. Just carpet and silence."
        "Yellowed lights glow above you like they haven’t been turned off in a decade, bringing out the stains on the wallpaper."
        "There’s a faint smell of industrial air freshener trying (and failing) to cover up mold."
        "You look behind you."
        "The door you came through is gone."
        "Just more hallway."

        menu:
            "Try the hotel room doors.":
                play sound "audio/lockeddoorknob.mp3"
                "The first is locked."
                stop sound fadeout 3.0
                "The second opens a crack - but there's only darkness inside. No room. Just… black."
                "The third has no handle at all. Just a brass plate with something unintelligible carved into it."
            "Shout for help.":
                show n surprise at left
                n "Hello?! Is anyone there?!"
                hide n
                "Your voice echoes too loudly. Like the hallway is mocking you."
            "Run.":
                "The corridor stretches. And stretches. The carpet pattern repeats endlessly like a broken video game texture."
        
        "A door creaks open next to you, though you didn’t try this one."
        "A clawed hand darts out and yanks you inside."
        scene bg_hotel_room
        play sound "doorclose.mp3"
        stop music fadeout 3.0
        play music "audio/ambience.mp3"
        "The door slams shut behind you, locking with a sharp click, a sound that has become uncomfortably familiar."
        show n surprise at left
        n "What the-?!"
        show h serious at center
        v "Shhh! You wanna wake up the wallpaper?"
        show h serious at right
        "The man in front of you quickly shakes his oversized sleeves over his hands, hiding away sharp-tipped claws, his thin antennae twitching."
        "You're standing inside what might have once been a hotel room. Maybe. Now, it’s a bizarre bachelor pad meets horror movie set."
        "There's a stained couch with broken springs. The wallpaper peels into the shape of something vaguely insectoid."
        "On the counter sits instant noodle cups, a stapler with no staples, and a bottle of bug spray labeled simply, 'DO NOT DRINK.'"
        "Something skitters behind the mini-fridge."
        show n sigh at left
        n "Sorry, uh..."
        show n tired at left
        n "Who are you?"
        show h silly at right
        h "Name's Hutch. You’re new here, I can smell the panic sweat."
        show n tired at left
        n "...Gross."
        show h casual at right
        h "Relax. Just a friendly abduction."
        show n sigh at left
        n "I... okay. I guess I’ll just roll with that."
        n "..."
        show n surprise at left
        n "...There’s an axe in your head."
        show h silly at right
        h "Yeah, it’s kind of a look, right?"
        h "Listen. You crossed into a liminal plane."
        show h smirk at right

        h "And not the kind you fly on, hah."
label hutch_conversation:

    menu:
        "Seriously, what is this place?" if not asked_place:
            $ asked_place = True
            jump ask_place

        "Why is there an axe in your head?" if not asked_axe:
            $ asked_axe = True
            jump ask_axe

        "How long have you been here?" if not asked_time:
            $ asked_time = True
            jump ask_time
        
        "So what's up with the... uh, antennae?" if not asked_antennae:
            $ asked_antennae = True
            jump explain_features

        "...I think that's all." if asked_place or asked_axe or asked_time or asked_antennae:
            jump continue_hutch
label ask_place:
    show h casual at right
    h "You're in the liminal plane, a space between realities..."
    h "It’s always an accident. Wrong turn, wrong thought, wrong moment. Boom! Welcome to purgatory with worse lighting."
    h "They feed off isolation. Empty buildings, echoey rooms, too many lights but no shadows."
    h "A pretty spooky kinda place, really."
    jump hutch_conversation
label ask_axe:
    show h silly at right
    h "This? Oh, just a little argument I had with a different... guest. No biggie."
    show n tired at left
    n "There's a looot of blood."
    show h casual at right
    h "Oh yeah, I forgot about that."
    show h silly at right
    h "Turns out you can't die here! Ain't that fun?"
    menu:
        "It's, uh, nice.":
            h "Thanks!"
            $ relationship_hutch += 1
        "Does it hurt?":
            h "Eh, you kinda get desensitized to it."
    jump hutch_conversation
label ask_time:
    show h casual at right
    show n tired at left
    h "Time's weird here. Been too long to count properly."
    h "Kinda hard to keep track of time without clocks."
    jump hutch_conversation
label explain_features:

    show h serious at right
    h "...Kind of a rude question, don't you think?"
    show n surprise at left
    n "Oh, sorry-"
    show h silly at right
    h "I'm just playin' with ya. I don't really care, haha."
    show h casual at right
    h "This place kindaaa corrupts you, both physically and mentally."
    show h silly at right
    h "'Course, I would say the mental part is debateable. I mean, I turned out fine!"
    n "...Yeah, I see that."
    $ relationship_hutch -= 1
    jump hutch_conversation

label continue_hutch:
    show h casual at right
    show n tired at left
    h "You're a lot nicer than the last person who came through here."
    "He gestures vaguely toward the rusted axe embedded in his head. A slow drip of blood slips down his temple, unnoticed or unbothered."
    h "Though I can't say I blame them. Staying too long in here has the tendency to drive you nuts."
    h "Some of us survived around here by creating 'pocket zones'. Safe spots. Shared housing, more or less. Helps with the isolation."
    "He leans against the peeling wallpaper. It flutters under his sleeve like it's breathing."
    h "Find a roommate. Stay grounded. Or..."
    menu:
        "Or what?":
            show h serious at right
            h "You dissolve. Both physically and mentally."
            h "First, you stop remembering your last name. Then you stop remembering why that matters."
            h "Soon, you start believing you’ve always lived in a wallpapered hallway, and that silence is your only friend."
            h "You eventually become part of the scenery yourself."
            h "Seen it happen. Not pretty."
            show h casual at right
            h "Who knows, the wall you're leaning on right now could've been someone who couldn't find a place to stay at."
        "Can I leave?":
            h "Maybe."
            h "If you find a stable exit. Or a friend who knows the maze. They exist. Theoretically."
            h "Never seen anyone actually pull it off. But hey, I’d love to be proven wrong."

        "...So, are you looking for a roommate?":
            show n sigh at left
            h "Damn. Moving a bit quick, huh?"
            show h silly at right
            h "At least take me out to dinner first."
            h "You're gonna have to chat me up a little more if you wanna move in."
            show h casual at right
            h "You're off to a good start, though."
            $ relationship_hutch += 1

    show h casual at right
    h "By the way, you never introduced yourself."
    menu:
        "Introduce yourself":
            show n tired at left
            n "The name's Nicolas."
            show h silly at right
            h "Very nice to meet you, Nicky. Can I call you Nicky?"
            show h casual at right
            h "Hope you're not picky about centipede legs in the sink."
            $ relationship_hutch += 1

        "Stay silent":
            show n sigh at left
            n "...I'd rather not say."
            show h serious at right
            h "Stingy, aren't ya? That’s fine. Mystery types are always fun."
            show h silly at right
            h "Just don't expect a toothbrush cup on the vanity with your name on it."
    show h silly at right
    h "You want something to eat?"
    show n surprise at left
    n "You get food in here?"
    h "Food makes it's way in here pretty often, actually."
    show h casual at right
    h "Mostly pre-packaged junk - granola bars, stale chips, the occasional pack of gummy worms."
    h "It's not like anyone really feels hungry here, but eating keeps your brain from unraveling too fast. Comfort ritual, I guess."
    "Now that he mentioned it, you realize that you haven't felt much hunger or thirst since coming here."
    "The exhaustion you felt previously seems to also have dissipated."
    menu:
        "Sure.":
            show n tired at left
            h "I think I’ve got a bag of chips 'round here somewhere…"

            hide h
            pause(1)
            play sound "audio/rummage.mp3"
            "You hear the rustle of bags and a drawer slamming shut somewhere in the other room."
            stop sound fadeout 1.0

            show h silly at right
            h "Got it! Barbecue flavor. The best kind, obviously."
            show h casual at right
            h "You want the whole bag, or are we sharing?"

            $ relationship_hutch += 1
        "I’ll pass.":
            show h silly at right
            h "Suit yourself. More MSG for me."
    
    menu:
        "...Can I stay?":
            if relationship_hutch > 2:
                show h silly at right
                h "...y'know what, sure!"
                h "You seem like a pretty fun guy. A little damp around the edges, but I won’t hold that against you."
                h "We’ve got a spare mattress... or, uh, half of one. Ignore the sounds coming from underneath."
                show n surprise at left
                n "...What do you mean, 'we'?"
                "Hutch waves his sleeve towards the shadowed corner of the room."
                "A large insect, about the size of the palm of your hand, raises a segmented limb in what almost seems like a wave."
                "It scuttles around in cheerful circles before disappearing into the shadows."
                n "..."
                show n tired at left
                n "Of course."
                jump hutch_ending
            else:
                show h smirk at right
                show n tired at left
                h "Not sure I trust you, sorry bud."
                h "It’s not personal, promise. I’ve just had... some regrettable house guests before."
                "A drop of blood drips down his face as if to accentuate his point."
                h "So no offense, but I’d rather not wake up one day with my bed replaced by a pit of teeth again."
                show n surprise at left
                n "That's... weirdly specific."
                h "Yup. Welcome to liminal leasing."
                show h casual at right
                h "Tell you what, though. I’ll be generous. I’ll give you the instructions to the next level."
                n "There are levels now?"
                h "Kinda. Floors, pockets, layers of unreality, pick your poison."
                
        "I should get going.":
            show h casual at right
            h "Aww, leaving already? And here I thought we were just starting to trauma-bond."
            h "Fair enough. Some folks just aren’t the nesting type."
            show h serious at right
            h "But careful out there. This place likes loners. Gets all clingy if it senses you're free-range. It likes to chew on the edges of people."
            show n surprise at left
            n "...Clingy?"
            show h casual at right
            h "Keep wandering and you'll get what I mean. Maybe." 
    show h casual at right
    h "Anyway. If you’re heading out, you’ll want the elevator. There’s one that still kinda works."
    h "End of the hallway. Walk to it, you'll see a door that looks half melted. Knock three times on it."
    h "Then turn around. Walk the same path back to the other end of the hall."
    h "Then, and only then, take the first door on your left."
    show n tired at left
    n "That... doesn’t make any sense."
    show h smirk at right
    h "Yeah, well, neither does this place. Don’t try to logic your way through a place that punishes linear thinking."
    h "Trust the nonsense. Or don’t. But don't say I didn't warn you."
    hide h
    scene bg_hotel
    play sound "audio/doorclose.mp3"
    stop music fadeout 3.0
    "Hutch gives you a lazy wave as you step into the hallway, and he closes the door behind you with a click."
    play music "audio/basement.mp3"
    "The walls hum faintly. The lights flicker, and the silence feels padded, like soundproofed dread."
    "Pressure builds in your ears, muffling the echoes around you."
    show n tired at center
    n "Okay... end of the hallway. Knock three times on melted door. Then back. Then left. Totally normal directions."
    menu:
        "Follow Hutch's instructions.":
            "Best not to stray, even if it does seem pointless."
            "The rules of this place seem odd enough."
            "You reach the end of the hallway. A door stands before you, its right half sagging and oozing like molten lava, the doorknob missing."
            "You knock three times."
            play sound "audio/knock.mp3"
            "Tap. Tap. Tap."
            "..."
            play sound "audio/scratching.mp3"
            "Something scratches on the other side."
            stop sound fadeout 5.0
            "You turn around quickly walk back down the hallway, retracing your steps."
            "Footsteps follow behind you, but maybe it's just the echo of your own. Something compels you not to turn around."
            "You reach the end of the hallway, the door on your left looking identical to the ones around it."
            "You hesitate. The handle is warm."
            "The door opens, and inside you find..."
        "Head straight for the door.":
            "Screw it. Logic should apply, even here."
            "You head straight for the left door at the end of the hallway, and..."
            play sound "audio/lockeddoorknob.mp3"
            "It's locked. Obviously"
            "You turn around, and the hallway you came from looks... off."
            "The design on the wallpaper is just slightly different. The doors are a cooler shade of orange."
            "A low hum rises behind your eyes. Your head hurts."
            "...Maybe it would've been better to listen to Hutch's instructions."
            jump voided_ending
    scene bg_elevator
    stop music fadeout 10.0
    play sound "audio/dooropen.mp3"
    play music "audio/ambience.mp3"
    "...the interior of an elevator."
    "The blurry metallic walls reflect back a blurry distortion of your own figure. You swear it has more limbs than it should."
    "There are three buttons to choose from, though the symbols seem to constantly blur and shift before your eyes. It seems like you're on the first 'floor' of this place."
    "Which button do you press?"
    menu:
        "The second button":
            play sound "audio/elevatorchime.mp3"
            "You press the second one on instinct. It gives a quiet chime, and the floor hums beneath you."
            play sound "audio/elevatormusic.mp3"
            "Tinny elevator music begins to play, sputtering through unseen speakers."
            jump movie_theater
        "The third button":
            "The button flashes red."
            "It seems like it's currently out-of-order... or rather, still in development."
            "That one’s... not ready. Or it’s locked. Or maybe it’s just pretending."
            "Still, the elevator begins to move, shuddering softly."
            "You’re not sure where it’s taking you."
            jump movie_theater
        
label movie_theater:
    scene bg_movie_theater
    show n tired at center
    stop sound fadeout 3.0
    play sound "audio/elevatorchime2.mp3"
    
    "The elevator opens with a ding."
    stop music fadeout 3.0
    play music "audio/lightsbuzzing.mp3"
    "You step into what might've once been a bustling movie theater."
    "Now it's hollowed out, swallowed by dust and buzzing silence."
    "Neon lighting casts flickering shadows across torn posters and snack machines full of popcorn that jitter and crackle like static."
    "When you turn around, the elevator is gone, instead replaced by open space and an upwards escalator that only moves down."
    jump movie_choice
label movie_choice:
    menu:
        "Go upstairs." if not escalator:
            scene bg_movie_theater
            $ escalator = True
            jump escalator
        "Check out the hallways." if not hallways:
            $ hallways = True
            jump hallways
        "Inspect the snack counter.":
            scene bg_movie_theater
            jump movie_continue
label escalator:
    "You struggle to climb up the escalator, slowly making your way up the escalator."
    "You reach the top, only to see a large gap separating it from the tiles of the second floor."
    "You stand still, letting the escalator bring you down to where you started."
    jump movie_choice

label hallways:
    scene bg_movie_theater_hallways
    "You cautiously look down the dark corridors of the theater."
    play sound "audio/scream.mp3"
    "Loud screams and rattling echo down the hall, the faces on posters surrounding you blurring and distorting."
    stop sound fadeout 3.0
    "The sounds fade, giving way to a rumbling bass that thumps beneath your feet like a heartbeat."
    "Maybe you shouldn't go too deep in."
    menu:
        "Go back.":
            "Best not to get too lost in here. Who knows what's wandering these halls."
            scene bg_movie_theater
        "Push forward.":
            jump voided_ending
    jump movie_choice

label movie_continue:
    "The counter is slightly sticky, the soda machine humming and hissing loudly, the neon lights reflecting off the labels." 
    play sound "audio/drip.mp3"
    "Liquid drips slowly from each of the nozzles in rhythmic intervals, syrupy drops disappearing into the dark abyss below the grate."
    stop sound fadeout 5.0
    play sound "audio/rummage.mp3"
    "You hear a rustle. Then a shudder."
    "Inside the cracked glass casing of the popcorn machine, the kernels begin to tremble."
    "Not just a few. The whole batch."
    stop sound fadeout 5.0
    "The machine vibrates like something beneath it is clawing upward."
    
    show n surprise at center
    n "What...?"
    show n surprise at left
    show k excited at right
    "Without warning, the top of the popcorn explodes outward, kernels fly in every direction like edible confetti."
    "A wild mop of black hair bursts upward from beneath the snack sea, followed by a pair of oversized 3D glasses and an ecstatic grin."
    v "WHOA! A guest!"
    show n surprise at left
    n "Gah!"
    show k happy at right
    v "Whoops! Sorry about that, it's been a while since I've seen anyone 'round here."
    n "Were you... living in the popcorn machine?"
    show k casual at right
    v "Temporarily. It's warm. Smells nostalgic. Good acoustics. Full of snacks."
    show k happy at right
    "They disappear back down into the flood of popcorn, before popping up on the other side of the counter, smelling of artificial butter, stray pieces stuck to their hair."
    "They lean onto the counter with exaggerated swagger, their glasses glinting in the neon lights of the theater."
    v "What's cool?"
    menu:
        "Definitely not this place.":
            show n sigh at left
            n "Definitely not this place. It's like a haunted mall food court."
            v "Nuh uh! That’s what makes it cool! No customers. No lines. Just ambient dread and bottomless soda syrup."
            show k casual at right
            v "Plus, I live here. Kinda rude to say that about someone's home."
            n "...Sorry."
            $ relationship_kernel -= 1

        "You're cool, I guess.":
            show n tired at left
            $ relationship_kernel += 1
            show k excited at right
            v "Heh. Of course I am."
            "They push their glasses up with a dramatic flourish of their hand."
            show k happy at right
            v "Kidding, kidding. You don't have to butter me up, I've already got enough on me."
            show k excited at right
            v "Appreciate the compliment, though"

        "Nothing is cool anymore.":
            show n sigh at left
            n "Cool? Nothing feels cool. Everything’s wrong."
            v "Oof. Harsh but fair. Liminal crisis, huh? Been there. Still there."
            "They give a slight shrug."
    show k happy at right
    "They toss a piece of popcorn in the air and catch it in their mouth. Their aim is… surprisingly good."
    k "Anyway, I’m Kernel. One L. Popcorn-lover, movie nerd, anxiety-certified."
    n "Nicolas. Uh, nice to meet you?"
    "They grin at you, one leg audibly bouncing behind the counter."
    "Suddenly, they clap their hands."
    show k casual at right
    k "... We should probably get outta here. Not great to stay outside of the pocket spaces for too long."
    "Kernel hops over the counter with practiced ease, grabbing your arm with surprising strength."
    scene bg_movie_theater_hallways
    show k happy at right
    show n tired at left
    "They drag through the hallways of the theater, tapping their fingers as they count the seconds out loud."
    "They take an abrupt right turn, opening the double doors of a showing room with a flourish."
    k "Four Mississippi... Five Mississippi... Here we are!"
    show k excited at right
    "They press the button of a water fountain, though nothing comes out, before pushing open the set of tall, creaky double doors beside it with the confidence of a king."
    scene bg_movie_seats
    show k excited at right
    show n tired at left
    play sound "audio/dooropen.mp3"
    k "Home sweet home!"
    "Inside is a wide, empty showing room. The chairs are threadbare but oddly inviting. The flickering projector casts dancing shadows along the back wall."
    "The oppressive sensation from the hallway fades away. The static in your brain fizzles out."
    "Kernel flops into a broken theater seat, crossing their legs. It squeaks loudly but holds."
    
    k "Anyway, back to business!"
label kernel_conversation:
    menu:
        "Ask about their name." if not k_ask_name:
            $ k_ask_name = True
            n "Kernel, like… popcorn kernel?"
            show k happy at right
            k "Exactly."
            n "...Is that your real name?"
            show k excited at right
            k "Nope."
            "You wait for further elaboration. The seconds bleed by."
            show k casual at right
            k "Sorry, um..."
            k "It's been a while. I don't remember what my name used to be."
            show k happy at right
            k "So I just go by Kernel now."
            jump kernel_conversation


        "Ask how long they've been here." if not k_ask_time:
            $ k_ask_time = True
            n "How long have you been... living here?"
            show k casual at right
            k "Mmm… hard to say. A while. Maybe since the last Hobbit movie. Or the first. Honestly, they all blur together."
            k "Time loses all meaning here."
            n "How'd you end up here, anyway?"
            k "Stayed behind after my shift at my local theatre. Went down this weird service hallway behind the screen. Walked out into this place instead."
            jump kernel_conversation

        "Comment on their glasses." if not k_ask_glasses:
            $ k_ask_glasses = True
            n "You always wear those 3D glasses?"
            show k happy at right
            k "Yeah. Helps me see stuff. Stuff can look pretty freaky around here. Plus they make me feel super retro."
            show k casual at right
            k "...Do you think they're cool?"
            menu:
                "Yeah":
                    show k excited at right
                    k "Sick!"
                    $ relationship_kernel += 1
                "Uh...":
                    show k casual at right
                    k "...Yeah, I get it."
                    $ relationship_kernel -= 1
            jump kernel_conversation
        "Ask if they know Hutch." if not k_ask_hutch and relationship_hutch >= 1:
            $ k_ask_hutch = True
            show k casual at right
            k "Oh yeah! He's ome of the guys that lives on the hotel floor, right?"
            show k happy at right
            k "He stops by from time to time to grab food from the snack bar."
            show k casual at right
            k "He kinda gives me the heebie jeebies, though. Too comfortable with bugs, in my opinion."
            k "He's fine, though."
            jump kernel_conversation
        "I think that's all." if k_ask_glasses or k_ask_name or k_ask_time or k_ask_hutch:
            show k happy at right
            k "Great!"
            k "..."
            show n tired at left
            n "..."
            show k casual at right
            k "Uh..."
            jump movie_conversation

label movie_conversation:
    show k happy at right
    k "Anyway. Tell me, what’s the latest from the Real World™?"
    k "People still doing Harlem Shakes? Jetpacks yet?"
    "They excitedly lean forward in their seat."
    show k excited at right
    k "Do we have flying cars yet?!"

    n "...Uh."
    menu:
        "Be honest.":
            n "No jetpacks or flying cars yet, sadly."
            show k casual at right
            k "Oh... lame."
            
        "Lie to them.":
            $ relationship_kernel += 1
            n "Oh yeah, people upload consciousness to the internet now. We built another moon. We've colonized Mars."
            show k excited at right
            k "NO WAY!! You're serious?!"
            menu:
                "Absolutely.":
                    k "That's so cool!!"
                "I'm kidding.":
                    show k happy at right
                    k "Man, you really got me there, huh?"
    show k casual at right
    k "So... what’s your deal? You passing through, or sticking around?"

    menu:
        "I'm looking for a way out.":
            n "I’m trying to get back. I took a wrong turn and now, here we are."
            k "Ah, a true liminal traveler. You might actually have a shot at escaping."

        "I don’t know anymore.":
            show n sigh at left
            n "I’m... not sure. It’s all blending together now."
            k "Yeah. That’s the first sign it’s working. Or not. Jury’s still out."

        "Maybe I’ll stay here.":
            $ relationship_kernel += 1
            n "This place isn’t the worst. Creepy popcorn aside."
            k "That's what I said... 300 days ago. Give or take a few movie marathons."
            if relationship_kernel >= 2:
                show k happy at right
                k "You can stay here with me if you'd like! It'd be nice to have company around."
                jump kernel_ending
            else:
                k "Maybe talk a little more first. I don't even know your favorite movie snack yet."
    "A movie starts playing on the screen in front of you and Kernel."
    play sound "audio/waterfall.mp3"
    "Water begins pouring out of the screen."
    show k happy at right
    k "Wow, these 4D graphics are great!"
    show n surprise at left
    n "Uh, Kernel, I don't think-"
    "The water laps at your ankles, before grabbing them with a surprising fierceness, the storm on screen building."
    show k casual at right
    k "Oops. Forgot about that."
    "You're quickly dragged into the screen, water swirling around you as rough waves crash over you."
    n "Kernel?!"
    show k excited at right
    k "You'll be fine, don't worry!"
    stop sound fadeout 5.0
    show k happy at right
    k "Tell Fishbone I said hi!"
    stop music fadeout 3.0
    
    jump poolroom

label poolroom:
    
    scene bg_pool
    show n sigh at left
    play sound "audio/splash.mp3"
    "You fall into a vast, dimly-lit indoor pool."
    stop sound fadeout 3.0
    play music "audio/pool_audio.mp3"
    n "Ugh..."
    "Sputtering, you haul yourself onto the edge, wringing the water from your clothes."
    "A face peers at you from within the depths of the water, black tendrils of hair swirling across the surface like spilled ink."
    "Her body seems... wrong. Fragmented. Slabs of tile shimmer where skin should be."
    "A fishtank is embedded in her chest. The glass warps slightly as fish drift through it, unbothered by the barrier."
    play sound "audio/splash2.mp3"
    "She pulls herself out of the water, her tiled feet clicking against the ground."
    "A few skeletal fish circle the air around her head. One stares at you with an empty, hollow eye."

    show f casual at right
    show n tired at left

    n "Uh... hi?"
    v "..."

    "She blinks. Says nothing. One of the fish tilts its body, like it's sizing you up."
    "One of the smaller goldfish spins in place."
    play sound "audio/footsteps2.mp3"
    "Without a word, she turns and trots away, water sloshing in the fish tanks."
    stop sound fadeout 3.0
    "After a few steps, she pauses and looks back at you expectantly."
    "A few of her fish linger behind, nipping and tugging at your sleeves."
    n "Alright, alright. I’m coming. You don’t have to chew on me."
    play sound "audio/footstepswet.mp3"
    "Your soaked shoes squelch loudly with every step, the echoes swallowed by the dark hallways."
    stop sound fadeout 3.0
    "She moves with uncanny grace, part human, part construct, before vanishing into the shadowed corner of a hallway."

    "You follow."
    scene bg_pool_room

    "You step into a surprisingly furnished space. Pool chairs have been pushed against the walls, draped in a ludicrous number of mismatched towels."
    "The floor and walls are a series of uneven bath tiles, some chipped, some missing entirely."
    "The center of the room drops down into a rectangular pool that takes up nearly half of the floor space. The water ripples in an irregular rhythm, as if breathing."
    show n tired at left
    show f casual at right
    n "So..."  
    n "You're Fishbone, right?"
    show f talk at right
    "She whispers something to the fish next to her."
    show f casual at right
    "One of the skeletal fish drifts in a lazy spiral around her before she gives you a slow, deliberate nod."
    jump fishbone_convo  

label fishbone_convo:
    menu:
        "Kernel says hi." if not fasked_kern:
            show f casual at right
            show n tired at left
            $ fasked_kern = True
            $ relationship_fishbone += 1
            f "...!"
            "Fishbone seems to brighten up at the mention of Kernel. Her teeth clatter as she forms silent words."
            "A fish near her chest glows faintly, doing a full somersault in the tank."
            n "Are you two friends?"
            "She gives you an enthusiastic thumbs-up."
            "A skeletal fish backflips, causing a small splash in the still water nearby."
            jump fishbone_convo

        "You don’t talk much, huh?" if not fasked_talk:
            show f bored at right
            $ fasked_talk = True
            $ relationship_fishbone -= 1
            f "..."
            "She raises an eyebrow at you, then rolls her eyes slowly. Her fingers tap against her throat and mouth, tile on tile."
            "The fish in her chest tank blows a bubble."
            show n sigh at left
            n "Right. Got it. Not your thing."
            jump fishbone_convo

        "Are you okay? You seem... like you’ve been here a long time." if not fasked_time:
            show n surprise at left
            show f casual at right
            $ fasked_time = True
            f "..."
            "She nods once, slow and solemn."
            "Her hand gestures toward her limbs, toward her chest - tile, glass, water, fish."
            show f talk at right
            "She taps on the glass embedded in her torso. It flexes inward with her touch, then a small fish passes through it, swimming lazy circles before settling again."
            menu:
                "Were you born like that?":
                    show f bored at right
                    $ relationship_fishbone -= 1
                    f "..."
                    "Her fish pause mid-swim and stare at you. Somehow, they radiate disappointment."
                    show n sigh at left
                    n "Right. Sorry. That was... dumb."
                
                "You stayed too long outside of the pocket spaces?":
                    show f casual at right
                    show n tired at left
                    $ relationship_fishbone += 1
                    "She nods, the light protruding from her head bobbing."
                    "Her teeth click together as her mouth moves, though no sound comes out."
                    "She lets out a silent but defeated sigh, shoulders drooping."
            jump fishbone_convo
        "That's all the questions I've got." if fasked_kern or fasked_talk or fasked_time:
            show f casual at right
            "Fishbone watches you quietly for a while, her head tilted like she’s listening to something only she can hear."
            "Then she gestures at you, one hand open, palm-up, followed by a light tap to her chest, then pointing at you again."
            show n surprise at left
            n "Oh. Uh. You want to know... about me?"
            "A few of her fish swim slow circles around her in a pattern that might be encouragement. Or boredom. Hard to say."
            show n tired at left
            n "I'm Nicolas, I'm, uh..."

            menu:
                "I'm just a guy who took the wrong turn in an airport.":
                    show n sigh at left
                    $ relationship_fishbone += 1
                    n "Honestly? I’m just a guy who took the wrong turn in an airport."
                    show n tired at left
                    n "Now I'm here, wandering whatever sort of purgatory of existential dread this is."
                    "Fishbone covers her mouth with one hand. Her shoulders shake like she might be laughing."
                    "A small group of fish dart around in amusement."

                "I’d rather not talk about it.":
                    show n sigh at left
                    n "I’d rather not talk about it, if that’s alright."
                    "Fishbone gives a small nod. The fish turn slowly in your direction in what seems like sympathy.."
            show f casual at right
            show n tired at left
            f "..."
            n "So..."
            menu:
                "Are you looking for a roommate?":
                    "Fishbone watches you quietly for a moment."
                    "One of her fish swims close to your head, inspecting you in a wide loop, and returns to her shoulder."
                    show f talk at right
                    "She tilts her head, the fish hovering near her ear, as if whispering something to her."
                    if relationship_fishbone >= 2:
                        show f casual at right
                        "She gives you a shrug, then nods. It’s not enthusiastic, but there’s a quiet acceptance in it."
                        "A small school of her fish begins working in unison, grabbing corners of towels, tugging at folding chairs, dragging items around the room like tiny movers."
                        "Together, they neatly lay out a stack of towels on one of the pool chairs, forming a dry(ish) space with surprising care."
                        "The skeletal fish positions itself on top like a tiny doorman."
                        n "I... appreciate that. Seriously."
                        "The corners of the rows of teeth on her face turn up in the semblance of a smile."
                        jump fishbone_ending
                    else:
                        show f casual at right
                        "After a moment, she shakes her head slowly. A single fish bobs up beside her and spins in a small, apologetic circle."
                        "The pool stills, just slightly."
                        n "...Right. That’s fair."
                        "You feel a sudden awareness of how loud your breathing sounds in the tiled room."
                        show n sigh at left
                        n "I think I'll take my leave."

                "I should get going.":
                    f "..."
            show n tired at left
            "Fishbone gives a slight nod, neither surprised nor offended. She flicks her wrist gently and a few fish begin reorganizing towels near the chair you were closest to."
            "You get the sense that your presence, while tolerated, has shifted something in the balance of her space, and she's setting it back in order."

            "The skeletal fish floats to your side, staring for a beat before nudging your arm once, firm but not unkind."
            "You’re not sure if that was goodbye or encouragement."

            n "Thanks for... not letting your fish eat me, I guess."

            "Fishbone allows the corners of her mouth to twitch upward, just barely. She gives you a wave goodbye as you set off back into the tiled hallways."
            scene bg_pool
           
            "It isn't long before the rooms around you start to repeat."
            "The same broken vending machine. The same discarded pool chairs. The same flickering EXIT sign, always too far to reach."
            jump voided_ending

                            


label hutch_ending:
    hide n
    hide h
    "You move into Hutch’s pocket-hotel. It smells like bug spray, dust, and sarcasm."
    "The furniture is vintage. Not the good kind, more like 'someone died on this couch ten years ago' vintage."
    "Your bed is a suspiciously clean mattress on a concrete floor. Hutch claims he 'pressure-washed it spiritually.'"
    "The bugs are… surprisingly respectful, once you establish boundaries. They keep away from your stuff, and are great listeners."
    "Hutch, for his part, makes for an oddly decent roommate. A bit messy and rough-around-the-edges, but with a bit of poking and prodding, he cleans up his messes."
    "People stop by often. Denizens from other areas, mostly, and the occasional lost traveler."
    "Some travelers heed Hutch's warnings. Some don't. Some get violent."
    "The axe that you've managed to pull out of his head usually serves as a good deterrent, in that case."
    "You don’t know how long you’ve been here now. Time drips instead of ticks."
    "But you're still you. That counts for something."
    "You never found an exit, but you found a roommate. And in a place like this, that’s a rare kind of miracle."
    "Ending 2"
    return
label voided_ending:
    hide n
    hide h
    "The lights overhead flicker in sync with your heartbeat. The walls stretch longer the more you walk." 
    "Every footstep echoes, but not in a way that sounds quite... right."
    "You try to scream for help, but your voice gets swallowed. Like the sound has no permission to exist here."
    "You sleep at some point. Or you think you do. It's hard to tell."
    "You start whispering to yourself just to hear a voice - your voice - but even that begins to feel wrong. Distant. Like it’s coming from behind a wall you can’t see."
    "Your name feels heavy in your mouth, so you stop saying it."
    "You forget why it mattered."
    "You forget it altogether."
    "Your hands look strange now. Stretched. Flat. Like you've been drawn on crumbled paper with a half-broken pencil."
    "Limbs you don't remember having move and twitch."
    "You feel like part of the floor. Like furniture without purpose. Like a thought someone forgot mid-sentence."
    "You do not find a roommate."
    "You do not find an exit."
    "..."
    "You find silence. And it welcomes you home."
    "Ending 1"
    return
label kernel_ending:
    hide n
    hide k
    "You end up moving into Kernel’s pocket-space."
    "Kernel watches movies. All the time. Movies you’ve never heard of. Movies you’re pretty sure don’t exist. Movies that start halfway through and loop endlessly."
    "You start sitting through double features, then triple features. Eventually, time stops being measured in hours or days, and instead in how many times you’ve rewatched the same movie."
    "At first, you think it’ll drive you mad. But over time, it starts to grow on you. You've lost count of how many times you've seen these same movies over and over."
    "Kernel seems unfazed. They treat every movie like it’s the first time they've ever seen it. Even when they're quoting it word-for-word."
    "You make a game out of trying to guess the endings before they happen. You’re almost always wrong. The films in this place play by their own rules."
    "Kernel talks during movies. A lot. Sometimes about the movie. Sometimes about their old job."
    "The background hum of conversation is a comfort that you never knew that you would treasure as much as you do now."
    "Hutch stops by to join your watch parties sometimes."
    "More often than not, it usually ends with Kernel chasing him out with a broom as the credits roll."
    "You and Kernel don’t really talk about escape anymore, though. Maybe there isn’t one. Maybe that’s okay."
    "You haven’t forgotten who you are, not exactly."
    "But now you’re also someone who rewatches the same movie three times in a row, just to hear a friend’s running commentary."
    "In a place like this, a friend is the best person you can have by your side."
    "Ending 3"

label fishbone_ending:
    hide n
    hide f
    "You stay with Fishbone."
    "Her pocket-space is quiet. Damp. The air always smells faintly of salt and chlorine."
    "She doesn’t speak, but she never really needs to."
    "The fish speak for her. In spirals. In soft taps on the glass. In the way they circle you when you’ve had a bad day."
    "At first, it’s hard to sleep. The walls gurgle. The lights flicker beneath the water instead of above it. The sounds are wrong."
    "But after a while, the silence becomes something else. Not empty. Just still."
    "You find small routines. Drying towels. Feeding fish that don’t need feeding. Rearranging pool chairs even though no one sits in them."
    "Fishbone leaves gifts sometimes. A towel folded into the shape of a fish. A strange snack from a vending machine that shouldn’t work."
    "She's always careful not to let you spend too long outside of the pocket-space, so that you don't end up like her."
    "It's nice having someone look out for you, at least."
    "The silence doesn’t bother you anymore. You've learned to hear the whispers of the things around you."
    "Plus, Kernel visits sometimes. You can see why the two are friends."
    "You’re not sure how long it’s been now. The water clocks don’t tick. But you’re still you. And she’s still her."
    "And the fish keep swimming."
    
    "Ending 4"
return
