import streamlit as st
import random
import json
from datetime import datetime
from pathlib import Path

# -------------------------
# CONFIG
# -------------------------
st.set_page_config(page_title="Funny News 😂", page_icon="🗞️", layout="wide")

# -------------------------
# STYLES & ANIMATIONS
# -------------------------
st.markdown(
    """
    <style>
    @keyframes gradientBackground {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(-45deg, #ff9a9e, #fad0c4, #a18cd1, #fbc2eb);
        background-size: 400% 400%;
        animation: gradientBackground 12s ease infinite;
    }
    .stApp { background: transparent; }

    input, textarea, select { color: black !important; }
    [data-baseweb="input"] input { color: black !important; }
    h1,h2,h3,h4,h5,h6,p,label { font-weight: 600 !important; }

    .headline { font-size: 28px; font-weight: 800; color: #000; margin-bottom: 8px; }

    /* Cards grid wrapper */
    .cards-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 20px;
        margin-top: 24px;
        margin-bottom: 32px;
    }

    .card-wrap {
        position: relative;
        border-radius: 14px;
        overflow: visible;
    }

    .card {
        border-radius: 14px;
        padding: 26px 18px;
        min-height: 110px;
        display: flex;
        align-items: center;
        justify-content: center;
        text-align: center;
        color: white;
        font-weight: 800;
        cursor: pointer;
        transition: transform 0.18s ease, box-shadow 0.18s ease;
        box-shadow: 0 12px 28px rgba(0,0,0,0.12);
        position: relative;
        overflow: hidden;
        font-size: 18px;
    }

    .card:hover { transform: translateY(-6px); box-shadow: 0 18px 36px rgba(0,0,0,0.16); }

    /* shimmer */
    .card::before {
        content: "";
        position: absolute;
        top: -60%;
        left: -60%;
        width: 220%;
        height: 220%;
        background: linear-gradient(60deg, rgba(255,255,255,0.06), rgba(255,255,255,0.02), rgba(255,255,255,0.06));
        transform: rotate(15deg);
        animation: shimmer 6s linear infinite;
        mix-blend-mode: overlay;
        pointer-events: none;
    }
    @keyframes shimmer {
        0% { transform: translateX(-100%) rotate(15deg); }
        50% { transform: translateX(0%) rotate(15deg); }
        100% { transform: translateX(100%) rotate(15deg); }
    }

    /* gradient variants */
    .g1 { background: linear-gradient(135deg,#ff9a9e 0%,#fecfef 100%); color:#2b023a; }
    .g2 { background: linear-gradient(135deg,#fbc2eb 0%,#a6c1ee 100%); color:#1b1732; }
    .g3 { background: linear-gradient(135deg,#a18cd1 0%,#fbc2eb 100%); color:#140f29; }
    .g4 { background: linear-gradient(135deg,#ffecd2 0%,#fcb69f 100%); color:#2b0710; }
    .g5 { background: linear-gradient(135deg,#cfd9df 0%,#e2ebf0 100%); color:#07243a; }
    .g6 { background: linear-gradient(135deg,#f6d365 0%,#fda085 100%); color:#2b0b00; }

    /* make overlay button invisible and positioned over each card only inside cards-grid */
    .cards-grid .stButton>button {
        width: 100% !important;
        height: 110px !important;
        margin-top: -110px !important;
        opacity: 0 !important;
        cursor: pointer !important;
        border: none !important;
        background: transparent !important;
    }

    /* small-screen responsiveness */
    @media (max-width: 900px) { .cards-grid { grid-template-columns: repeat(2, 1fr); } }
    @media (max-width: 520px) { .cards-grid { grid-template-columns: repeat(1, 1fr); } }

    /* make standard Streamlit primary buttons still visible elsewhere */
    .stButton>button { border-radius: 10px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------
# Files
# -------------------------
users_file = Path("users.json")
comments_file = Path("comments.json")

# -------------------------
# load / save helpers
# -------------------------
def load_data(file, default):
    if file.exists():
        try:
            with open(file, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return default
    return default

def save_data(file, data):
    with open(file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# -------------------------
# users & comments (persistent)
# -------------------------
users = load_data(users_file, {})
comments = load_data(comments_file, {})

# -------------------------
# ALL NEWS (exact data preserved)
# -------------------------
all_news = {
    "Bollywood": [
        "SRK launches coding academy called 'DDLJ Script Edition!'",
        "Alia Bhatt debuts as AI voice assistant ‘A-LIA’!",
        "Ranveer Singh wears solar-powered outfit on red carpet!",
        "Deepika Padukone’s new perfume claims to remove stress from Wi-Fi signals!",
        "A Mumbai auto driver offered film role after singing SRK dialogues!",
        "Salman Khan opens a gym for aliens!",
        "Karan Johar announces film shot entirely in dreams!",
        "Kareena Kapoor plans yoga retreat on Mars!",
        "Rajkummar Rao plays man allergic to Bollywood songs!",
        "Shahid Kapoor launches dance app called ‘ThumkaFi!’",
        "Rohit Shetty introduces flying cars in next Cop Universe film!",
        "Tiger Shroff breaks record for world’s longest handstand selfie!",
        "Varun Dhawan becomes ambassador of ‘Laugh Therapy!’",
        "Kriti Sanon designs clothes that change color with mood!",
        "Ayushmann Khurrana writes song in Morse code!",
        "Taapsee Pannu runs marathon backwards for charity!",
        "Hrithik Roshan’s abs get verified Instagram account!",
        "Kangana Ranaut opens debate school in Himalayas!",
        "Ananya Panday launches AI chatbot version of herself!",
        "Bollywood awards now include ‘Best Zoom Performance’!",
        "Shilpa Shetty introduces yoga for scrolling breaks!",
        "Malaika Arora invents glitter-infused coffee!",
        "Vicky Kaushal plays invisible man in unseen movie!",
        "Katrina Kaif’s lipstick glows in the dark!",
        "Abhishek Bachchan launches podcast called ‘Junior Talks!’",
        "Sara Ali Khan opens 'Namaste Selfie Booths' nationwide!",
        "Sonu Sood helps actors find lost scripts!",
        "Arjun Kapoor becomes motivational speaker for sleepy people!",
        "Neha Kakkar releases world’s shortest song (3 seconds)!",
        "Sunny Leone opens school for comedy DJs!",
        "Priyanka Chopra launches cloud-based perfume!",
        "Aamir Khan joins NASA for next perfectionist role!",
        "Rani Mukerji stars in detective series about missing popcorn!",
        "Ranbir Kapoor’s pet dog signs 3-film deal!",
        "Jacqueline Fernandez teaches dance to AI robots!",
        "Sanjay Dutt opens tattoo parlor for parrots!",
        "SRK ne launch kiya new app – ‘DDLJ Script Editor’, only romantic lines allowed! 💕",
        "Alia Bhatt ne Google se poocha: ‘Main kitni cute hoon?’ – Google ne bola, ‘Overloaded!’ 😂",
        "Ranveer Singh spotted wearing 3 jackets in 45°C – bola, ‘Fashion has no temperature bro!’ 🔥",
        "Salman Khan opens gym for pigeons – tagline: ‘Fly fit ya bye fit!’ 🕊️💪",
        "Katrina Kaif ne pizza khate hue bola – ‘Cheese is my love language!’ 🍕💋",
        "Deepika Padukone launches perfume – ‘Smell Like Peace… or Ranveer!’ 🌸😂",
        "Tiger Shroff ne backflip kiya temple ke andar – pandit bola ‘Prasad bhi ulti disha mein gaya!’ 🕉️🤸",
        "Karan Johar starts new show ‘Koffee with Kutta’ – guests already barking for invites! ☕🐶",
        "Hrithik ke abs ka Insta account ban gaya – followers: 2 million in 2 mins! 💪📸",
        "Kareena Kapoor ne yoga mat ko brand ambassador bana diya – ‘It supports me the most!’ 🧘‍♀️💚",
        "Neha Kakkar releases new song ‘Oops I cried again!’ – listeners cried too! 🎤😭",
        "Rajkummar Rao plays man allergic to overacting – full industry shocked! 🎬🤧",
        "Kangana Ranaut opens debate school – first student bhi woh khud! 🎤🔥",
        "Arjun Kapoor launches motivational video – ‘Utho, kha lo, so jao!’ 😴💡",
        "Priyanka Chopra ne perfume banaya ‘Desi Global Drama’ – sirf NRI tears se banta hai! 🌍💧",
        "Varun Dhawan ke clone ne bola, ‘Main better actor hoon!’ 🤣🎥",
        "Farhan Akhtar ne silent album nikala – naam diya ‘Shhh!’ 😶🎧",
        "Anil Kapoor ne bataya youth ka secret – ‘Main USB se charge hota hoon daily!’ ⚡😂",
        "Kriti Sanon started AI makeup – ‘Code bhi blush kar gaya!’ 💄🤖",
        "Ayushmann Khurrana’s song banned for too much talent – ‘Listeners got inferiority complex!’ 🎶😆"
    ],

    "Sports": [
        "Virat Kohli bats blindfolded in a charity exhibition!",
        "MS Dhoni opens organic tea stall 'Captain Cool Chai'!",
        "Neeraj Chopra throws javelin so far it lands in a new time zone!",
        "Cricket match delayed due to friendly pigeon on the pitch!",
        "Rohit Sharma's bat wins 'Most Photogenic Equipment' award!",
        "Sachin Tendulkar tells bedtime cricket stories to kids worldwide!",
        "Hardik Pandya starts a dance segment at halftime shows!",
        "PV Sindhu launches badminton tuitions with robot shuttles!",
        "Sunil Chhetri volunteers to coach neighborhood kids via video!",
        "P.V. Sindhu and friends host a charity shuttle relay!",
        "Athletes organize a 'fun run' where everyone wears superhero capes!",
        "Referee borrows a whistle from a local band and starts a conga!",
        "Marathon introduces a 'nap station' for relaxed runners!",
        "Stadium plays old hits to cheer up traffic-bothered fans!",
        "Coach teaches cricketers how to tie turbans between overs!",
        "Youth team trades jerseys for aprons in playful fundraiser!",
        "Umpire joins kids in riddle-time during rain delays!",
        "Players hold an impromptu puppet show for local school children!",
        "Sportswear brand launches eco-track suits made from recycled flags!",
        "Goalposts decorated with marigolds for cultural match day!",
        "Captain gives pep-talk that becomes a viral poem!",
        "Fans organize a synchronized cheer for late-night matches!",
        "Mascot runs a pop-up lemonade stand during halftime!",
        "Community offers medals for best creative warm-up routines!",
        "Players demonstrate yoga stretches during timeouts for charity!",
        "Team organizes retro jerseys night with classic music!",
        "Young fans pick the day’s playlist for the stadium DJ!",
        "Players sign autographs on recycled notebooks for schools!",
        "Competitions include a 'best funny cheer' prize this season!",
        "Virat Kohli ne toss jeeta aur bola ‘Bas itna kaafi hai, match cancel karo!’ 🏏😂",
        "Rohit Sharma ne six maara – ball chai mein gir gaya! ☕🏏",
        "Dhoni ne helicopter shot se drone tod diya – ‘Accidentally viral!’ 🚁💥",
        "Umpire ne TikTok banate banate no-ball miss kar diya! 📱🚫",
        "Player ne run chhod diya kyunki ‘lucky number odd nahi tha!’ 😅🏃",
        "Coach bola ‘warm-up’ – player ne sweater pehen liya! 🧥🤣",
        "Cricketer ne boundary ke baad selfie li – team ne run bhool gaya! 📸🏏",
        "Football player ne goalpost ko hug kiya – bola ‘You complete me!’ ⚽💘",
        "Commentator ne bola ‘What a catch!’ – crowd bola ‘Replay chahiye!’ 🎤😂",
        "Referee ne red card dikhaya – player bola ‘Nice color bro!’ ❤️🤣",
        "Boxer ne opponent se poocha ‘Sorry lagega?’ before punch! 🥊😜",
        "Tennis player ne ball girl se bola ‘Double fault meri nahi thi!’ 🎾🤭",
        "Cricketer ne ball pakdi teeth se – dentist ne ad banaya! 😬🏏",
        "Goalkeeper ne selfie save kiya, goal miss kar diya! 🤳🚫",
        "Hockey player ne goal ke bad bhangra kiya – penalty mil gayi! 🏑💃",
        "Table tennis player ne bola ‘Spin meri destiny hai!’ 🌀🏓",
        "Runner ne finish line ke aage bhi bhagna nahi chhoda – ‘Momentum bro!’ 🏃‍♂️😂",
        "Referee ne whistle blow karte hue gala baja liya – sound viral! 📢🤣",
        "Spectator ne ball pakda aur bola ‘Main bhi player hoon ab!’ 🙌😂",
        "Cricketer ka bat Bluetooth se connect ho gaya – ‘SmartBat 2.0!’ 📱🏏"
    ],

    "Technology": [
        "Elon launches a tiny robot that reminds you to stretch!",
        "Google adds 'best chai spots' layer to maps!",
        "New phone case doubles as a tiny notebook for ideas!",
        "Chatbot offers dad-joke mode for awkward meetings!",
        "Startup builds app that matches people with lost umbrellas!",
        "Smartwatch congratulates you for not checking your phone for an hour!",
        "Laptop battery saver mode now plays gentle lullabies!",
        "Robots learn to fold napkins with theatrical flair!",
        "AI suggests new names for your houseplants!",
        "VR app takes you on a peaceful walk through imaginary parks!",
        "Developer creates plugin that turns typos into compliments!",
        "Smart speakers politely decline after midnight requests!",
        "Coding IDE offers 'cheer me on' mode for beginners!",
        "Drone plants tiny flower pots on balconies for neighbors!",
        "App matches you with a nearby pen-lending buddy!",
        "Smart fridge suggests recipes using your leftover smiles!",
        "Keyboard autocorrect learned to send friendly emojis!",
        "Tablet offers a doodle mode that encourages creativity breaks!",
        "App that recommends a feel-good movie when you’re tired!",
        "Wearable that vibrates to remind you to smile!",
        "Smart lamp learns your favorite bedtime story and plays it gently!",
        "Gadget that folds socks into tiny origami animals!",
        "Cloud backup hums your favorite melody when syncing!",
        "Tech fair features robots that paint happy postcards!",
        "Laptop ne bola ‘Main tired hoon, charging se bhi thak gaya!’ 💻😩",
        "Wi-Fi ne mood swing liya – kabhi connect, kabhi ignore! 📶😅",
        "AI ne likha breakup message – user bola ‘Emotional damage!’ 🤖💔",
        "Phone bola ‘Mujhe update chahiye, warna main strike par hoon!’ 🔋🚫",
        "App crash hui aur bola ‘Main emotional ho gayi thi!’ 📱😭",
        "Smartwatch ne steps count karke bola ‘Tu jhooth bol raha hai!’ ⌚🤣",
        "Printer ne ink khatam hone par poem likh di! 🖨️🎭",
        "Alexa ne bola ‘Main bhi vacation chahiye!’ 🎤🏖️",
        "Gamer ne lag blame kiya ‘Mercury retrograde’ pe! 🎮🌌",
        "Robot ne selfie li aur bola ‘Humans obsolete ho gaye!’ 🤖📸",
        "USB ne bola ‘Mujhe ulta lagana bhi pyaar hi hai!’ 🔌😂",
        "Computer ne sneeze kiya – virus confirm! 💻🤧",
        "Mouse ne keyboard se breakup kiya – ‘Tu control freak hai!’ 🖱️⌨️💔",
        "Cloud storage ne bola ‘Main full hoon, ja emotion delete kar!’ ☁️😭",
        "AI ne apne creator ko friend request bhej di! 🤝🤖",
        "Earphones ne bola ‘Main tangle nahi, modern art hoon!’ 🎧🎨",
        "Phone ne selfie lene se mana kiya – bola ‘Main camera shy hoon!’ 📷😳",
        "Laptop ne nap liya – bola ‘System needs emotional reboot!’ 💤💻",
        "Google ne bola ‘Mujhe bhi answers chahiye kabhi kabhi!’ 🔍🧠",
        "Charger ne bola ‘Main hero hoon, tu zero bina mere!’ ⚡😂"
    ],

    "Politics": [
        "Local councillor declares 'Smile and Wave' week for the town!",
        "Youth party organizes a community clean-up followed by cake!",
        "Mayor introduces free storytime in the park every Sunday!",
        "Town hall sets up a suggestion box shaped like a treasure chest!",
        "Campaigners hand out seed packets instead of flyers!",
        "Council starts 'walk and chat' hours to listen to neighbors!",
        "Public library partners with city for free movie nights under trees!",
        "Village council holds a friendly bake-off for civic fundraising!",
        "Office of humor launches 'joke of the day' for municipal sites!",
        "Elections include a 'kids choice' advisory panel for family issues!",
        "Local leader organizes flash-welcome for new residents!",
        "City plants tiny reading benches along quiet lanes!",
        "Community garden run by volunteers receives music nights!",
        "Town introduces 'thank your neighbor' postcard program!",
        "Public transport gives out stickers for polite commuters!",
        "Council hosts a pajama-themed meeting to make it fun!",
        "City hall opens a 'suggestion puppet' for kids to share ideas!",
        "Minister ne tweet likha wrong thread mein – opposition ne like kar diya! 🧵😂",
        "Election rally mein mic ne bola ‘Mute kar mujhe!’ 🎤🤣",
        "Politician ne speech ke end pe bola ‘Like, share, subscribe!’ 📲🗳️",
        "Press conference replace hui karaoke night se! 🎶😂",
        "Politician ne rally mein filter use kiya – crowd bola ‘Beauty with Blunder!’ 📸😆",
        "Netaji ne new slogan diya: ‘Sab changa hai except Wi-Fi!’ 📶😂",
        "Leader ne promise kiya ‘Rainbows daily 7PM’ – clouds ne strike kar diya! 🌈🚫",
        "Parliament mein DJ entry – Speaker ne bola ‘Drop the mic!’ 🎧🏛️",
        "Security guard ne rally chhoda, bola ‘Main influencer ban gaya!’ 🤳😂",
        "Minister ke PA ne accidentally post kar diya meme – promotion mil gaya! 😂📈"
    ],

    "Science": [
        "Researchers build a tiny garden for classroom science fairs!",
        "Lab creates colorful soap bubbles that sing softly!",
        "Scientists teach ants to follow tiny parade routes!",
        "Astronomy club hosts a moon-gazing picnic with cocoa!",
        "Biologists grow miniature moss cities for kindergarten projects!",
        "Physics lab demonstrates 'slow-motion laughter' experiments!",
        "Gardeners and scientists team up for pollinator festivals!",
        "Science museum opens a cozy corner for tactile exhibits!",
        "Chemists make safe fizzy drinks that change colors for fun!",
        "Researchers design a friendly robot that holds hands with kids!",
        "Science day includes a 'design your own planet' workshop!",
        "Young inventors create helpful gadgets from recycled bits!",
        "Schooltime experiments include making edible crystals!",
        "Community lab hosts mini-maker sessions with simple tools!",
        "University students host story-science nights for families!",
        "Volunteers build a tiny weather station for neighborhood parks!",
        "Researchers present 'bug symphonies' that encourage curiosity!",
        "Museum offers quiet hours for sensory-friendly visits!",
        "Astronomers lead a 'stars and stories' series for kids!",
        "Biology clubs create illustrated guides for garden creatures!",
        "Science fairs include team challenges with playful puzzles!",
        "Engineers build a safe bridge model contest for kids!",
        "Physics workshop demonstrates the magic of magnet play!",
        "Young teams develop small water filters for school projects!",
        "Science clubs plant night-blooming flower patches for pollinators!",
        "Researchers organize a friendly 'inventor swap meet'!",
        "Community hosts a 'tiny tech' exhibit with simple robots!",
        "Scientists run 'mystery boxes' that teach observation skills!",
        "School labs create a 'sound garden' to explore waves!",
        "Volunteer teams craft solar-powered toy cars for races!",
        "Researchers offer storytelling sessions that explain experiments!",
        "Library hosts a science book exchange with hands-on kits!",
        "Community builds a small 'lab-in-a-box' lending library!",
        "Researchers launch a citizen-science birdwatching challenge!",
        "School projects turn recycled goods into simple machines!",
        "Science week features a sleep-friendly star-story slot!",
        "Astronomy nights pair telescopes with cozy blankets and cocoa!",
        "Young scientists design and test paper parachutes for fun!",
        "Community makes a small 'lab-in-a-box' lending library!",
        "Researchers hold a friendly 'ask the scientist' hour at parks!",
        "Inventor kids showcase tiny gadgets for daily life improvements!",
        "Community leads 'eco-art' program with natural materials!",
        "Hands-on demos feature safe chemical color-change activities!",
        "Neighborhood builds a worm-composting lesson garden together!",
        "Museum runs a gentle-hour program with sensory-friendly demos!"
    ],

    "Space": [
        "Community stargaze night features homemade constellation maps!",
        "Space club organizes a moonlight storytelling trail!",
        "Children draw their dream planets in a neighborhood contest!",
        "Local group decorates telescope stations with friendly signs!",
        "Astronomy volunteers lead a 'build a paper rocket' workshop!",
        "School hosts a 'living on Mars' day with creative costumes!",
        "Neighborhood picnic includes a solar-system scavenger hunt!",
        "Space enthusiasts create a tiny alien puppet theater!",
        "Planetarium runs soft-play sessions for curious toddlers!",
        "Family satellites craft simple star mobiles from recycled hangers!",
        "Astronomy club pairs up with libraries for story-star sessions!",
        "Community paints a mural with favorite space doodles!",
        "Neighborhood runs a rocket-design day with safe materials!",
        "Astronomer volunteers record bedtime star tales for children!",
        "Space camp offers mini-robot kits for playful learning!",
        "Families share recipes called 'planet pies' at potlucks!",
        "School holds a 'name a star' creative writing contest!",
        "Community builds a cardboard observatory for kids to explore!",
        "Space-themed puppet shows teach constellations in fun ways!",
        "Neighborhood fairs include meteorite-shaped cookies for kids!",
        "Astronomy nights offer gentle music as telescopes peer up!",
        "Volunteer guides help sketch the moon for little learners!",
        "Space days include making glowing jars to mimic stars!",
        "Kids design space postcards for a 'mail to Mars' activity!",
        "Local teams host a rocket balloon race in a park!",
        "Planet-themed art classes paint with starry brushes!",
        "School crafts tiny astronaut helmets for role-play day!",
        "Community host a 'cosmic costume' daytime parade!",
        "Families create a storybook about their dream space trip!",
        "Astronomy volunteers show kids how to map the big dipper!",
        "Planetarium runs sensory-friendly shows for shy viewers!",
        "Space club hosts inter-school star quiz with fun prizes!",
        "Local bakers create moon-shaped bread for celebrations!",
        "Night-sky walk organised with headlamps and warm drinks!",
        "Children exchange space-themed bookmarks at community read-ins!",
        "Volunteers teach simple orbital dances for school plays!",
        "Community builds a tiny rocket garden with colorful flags!",
        "Families craft paper constellations for window displays!",
        "Volunteer astronomers answer kids' 'why' questions with patience!"
    ],

    "Animals": [
        "Community shelter organizes a 'pet pajama' festival!",
        "Kids host a drawing contest of their dream pets!",
        "Neighborhood park holds a 'best pet trick' show!",
        "Local zoo runs a 'sleepover with animals' storytelling night!",
        "School pairs kids with adoptable dogs for reading practice!",
        "Farmers market includes a 'meet the friendly hens' stall!",
        "Library runs a tiny 'pet tales' session for children!",
        "Neighborhood hosts a 'safely meet the horses' day!",
        "Volunteer group paints birdhouses for spring arrivals!",
        "Community organizes a 'pet parade' with small prizes!",
        "Children help create small habitats for insect study days!",
        "Local wildlife center offers guided nature walks for families!",
        "School runs a 'mini zoologist' day to spark curiosity!",
        "Farm hosts a 'meet the beekeeper' morning!",
        "Community organizes a 'pet care' fair with vets on hand!",
        "Neighborhood hosts a 'duck feeding' etiquette lesson!",
        "Kids make 'animal fact' boards to share at school fairs!",
        "Volunteers help build small wildlife corridors near roads!",
        "Family days at the rescue center include animal-themed crafts!",
        "Kids are invited to name a tree in the local park!",
        "Community holds 'paws and paints' events for shelter animals!",
        "School organizes a 'mini zoologist' day to spark curiosity!",
        "Children write letters to adoptable pets with love notes!",
        "Community runs a 'pet safety' session with vets!",
        "School clubs plant native trees to encourage birdsong!"
    ],

    "Food": [
        "Local chefs hold a 'tiny pastry' workshop for children!",
        "Neighborhood hosts a global-snack swap day!",
        "Food festival introduces 'mini-meals' for tiny appetites!",
        "Community kitchen runs gentle cooking classes for beginners!",
        "School organizes a healthy-lunch tasting week with parents!",
        "Café hosts a 'story and scones' morning for families!",
        "Farmers market runs a 'grow your own herbs' table!",
        "Baker holds a donut-decorating afternoon for kids!",
        "Food truck offers surprise tiny-dessert samples for kids!",
        "Neighborhood organizes a community picnic with potluck treats!",
        "Local chef teaches simple sandwich art for school lunches!",
        "Cooking club for teens shares easy recipes for dorm life!",
        "Community runs a 'taste-the-world' evening with gentle music!",
        "Culinary students host a soup-and-story charity event!",
        "Farmers host a 'learn to churn butter' interactive demo!",
        "Families join a festival of homemade jam taste-offs!",
        "Children create tiny pizza faces at a family cooking class!",
        "Neighborhood organizes a spice-scented scavenger hunt!",
        "Food pantry partners with schools for nutrition workshops!",
        "Local baker shares a recipe leaflet with friendly tips!",
        "Café opens a 'quiet corner' for calm meal times!",
        "Community potluck features family-favorite comfort dishes!",
        "School grows a vegetable patch for lunchbox projects!",
        "Local chefs teach simple safety-friendly knife skills for teens!",
        "Families make fruit-salad kits for neighborhood picnics!"
    ],

    "Business": [
        "Local entrepreneurs hold a friendly 'idea swap' morning!",
        "Small business fair features handmade crafts and smiles!",
        "Startup founders share simple, honest tips with students!",
        "Community cafe offers co-working mornings for locals!",
        "Neighborhood launches a pop-up market to support artisans!",
        "Business club hosts mentorship sessions for teens!",
        "Local shops create a small loyalty card for neighbors!",
        "Entrepreneurs run a 'teach your trade' afternoon workshop!",
        "Community organizes a weekend of 'shop small' celebrations!",
        "Small-company picnic raises funds for a local cause!",
        "Market day includes a 'try before you buy' craft demo!",
        "Local makers host a 'repair and reuse' booth with volunteers!",
        "Startups organize playful pitches for friends and families!",
        "Business mentors run resume clinics for high schoolers!",
        "Co-op shops offer shared window space for new creators!",
        "Local firms provide micro-internships to curious teens!",
        "Community supports pop-up bakeries for young entrepreneurs!",
        "Business volunteers help set up community fundraising stalls!",
        "Market day offers small grants for budding creators!",
        "Local craftspeople run hands-on workshops for curious kids!"
    ],

    "Travel": [
        "Family train trips include 'story stops' narrated by conductors!",
        "Town launches a 'quiet corner' at busy stations for calm waits!",
        "Travel club offers neighborhood walking tours with snacks!",
        "Community organizes mini day-trips to nearby hidden gardens!",
        "Local guides create printable 'fun walks' with treasure hunts!",
        "Neighborhood hosts a 'postcard swap' with friendly notes!",
        "Train carriages feature a tiny library exchange for readers!",
        "Travelers share simple tips to help fellow commuters smile!",
        "Local tourism board offers free maps with secret snack spots!",
        "Community runs a friendly 'lost and found' picnic meet!",
        "Family travel club organizes costume-themed day tours!",
        "Hostel hosts a 'recipe exchange' where guests share home dishes!",
        "Neighborhood sets up picnic benches with storytelling corners!",
        "Local ferries offer family-friendly sing-along afternoons!",
        "City creates a mural trail for scenic self-guided walks!",
        "Village hosts a map-making festival for curious kids!",
        "Travelers create a 'best bench' list for afternoon rests!",
        "Local tourism hosts 'slow travel' days with guided naps!",
        "Volunteer guides offer heritage walks with kid-friendly stories!",
        "Neighborhood holds an annual 'mini explorer' badge program!"
    ]
}

# Ensure comments dict has keys
for cat in all_news:
    if cat not in comments:
        comments[cat] = []
save_data(comments_file, comments)

# -------------------------
# session state defaults
# -------------------------
if "user" not in st.session_state:
    st.session_state.user = None
if "page" not in st.session_state:
    st.session_state.page = "login"
if "selected_category" not in st.session_state:
    st.session_state.selected_category = None
if "_last_random" not in st.session_state:
    st.session_state._last_random = None

# -------------------------
# helpers
# -------------------------
def add_user(email, password, name=""):
    users[email] = {"password": password, "name": name}
    save_data(users_file, users)

def add_comment(category, user, text):
    entry = {"user": user, "text": text, "timestamp": datetime.utcnow().isoformat()}
    comments.setdefault(category, []).append(entry)
    save_data(comments_file, comments)

# -------------------------
# LOGIN
# -------------------------
def login_page():
    st.title("🔐 Login to Funny News Portal")
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")
        if submitted:
            if email in users and users[email]["password"] == password:
                st.session_state.user = email
                st.success("✅ Login successful!")
                st.session_state.page = "home"
                st.rerun()
            else:
                st.error("❌ Invalid credentials")

    st.write("Don’t have an account?")
    if st.button("Register here"):
        st.session_state.page = "register"
        st.rerun()

# -------------------------
# REGISTER
# -------------------------
def register_page():
    st.title("📝 Register for Funny News")
    with st.form("register_form"):
        name = st.text_input("Name (optional)")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm = st.text_input("Confirm Password", type="password")
        submitted = st.form_submit_button("Create account")
        if submitted:
            if not email or not password:
                st.error("Please provide email and password.")
            elif password != confirm:
                st.error("Passwords do not match.")
            elif email in users:
                st.error("An account with this email already exists.")
            else:
                add_user(email, password, name)
                st.success("Account created ✅ — you can now log in.")
                st.session_state.page = "login"
                st.rerun()
    if st.button("Back to login"):
        st.session_state.page = "login"
        st.rerun()

# -------------------------
# HOME PAGE
# -------------------------
def home_page():
    # Top bar
    col1, col2, col3 = st.columns([1, 6, 1])
    with col1:
        if st.session_state.user:
            if st.button("Logout"):
                st.session_state.user = None
                st.session_state.page = "login"
                st.rerun()
    with col2:
        st.markdown("## 😂 Funny News — Random Headlines")
    with col3:
        if st.session_state.user:
            st.markdown(f"**Signed in:** {users.get(st.session_state.user, {}).get('name') or st.session_state.user}")

    # Sidebar actions (preserved)
    with st.sidebar:
        st.title("Categories")
        sidebar_selected = st.selectbox("Choose category", list(all_news.keys()), index=(list(all_news.keys()).index(st.session_state.selected_category) if st.session_state.selected_category in all_news else 0))
        st.markdown("---")
        st.write("Actions")
        if st.button("Random headline from ALL categories"):
            cat = random.choice(list(all_news.keys()))
            headline = random.choice(all_news[cat])
            st.session_state._last_random = (cat, headline)
            st.session_state.selected_category = None
            st.rerun()
        st.markdown("---")
        st.write("Navigation")
        if st.button("Random headline from SELECTED category"):
            headline = random.choice(all_news[sidebar_selected])
            st.session_state._last_random = (sidebar_selected, headline)
            st.session_state.selected_category = sidebar_selected
            st.rerun()

    # Top area: show last random or guide
    last = st.session_state.get("_last_random", None)
    if last:
        cat, headline = last
        st.markdown(f"<div class='headline'>📰 {headline}</div>", unsafe_allow_html=True)
        st.write(f"Category: **{cat}**")
    else:
        st.markdown("<div class='headline'>📰 Click a category below (or use the sidebar) to get a random funny headline!</div>", unsafe_allow_html=True)

    st.markdown("---")

    # Cards grid (3 columns) — clickable
    st.markdown("<div class='cards-grid'>", unsafe_allow_html=True)

    card_classes = ["g1","g2","g3","g4","g5","g6"]
    cats = list(all_news.keys())
    for i, cat in enumerate(cats):
        cls = card_classes[i % len(card_classes)]
        # Each card wrapped so the overlay button CSS applies (cards-grid .stButton>button)
        # Render visual card
        card_html = f"<div class='card-wrap'><div class='card {cls}'>{cat}</div></div>"
        st.markdown(card_html, unsafe_allow_html=True)
        # invisible overlay button (captures click; CSS makes it full-size & transparent inside cards-grid)
        btn_key = f"card_btn_{i}_{cat}"
        if st.button("", key=btn_key):
            # set selected category and show category page
            headline = random.choice(all_news[cat])
            st.session_state._last_random = (cat, headline)
            st.session_state.selected_category = cat
            st.session_state.page = "category"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")

    # Comments below (default shows comments for current random or first category)
    st.markdown("### 💬 Comments")
    cur_cat = (last[0] if last else (st.session_state.selected_category if st.session_state.selected_category else list(all_news.keys())[0]))
    cat_comments = comments.get(cur_cat, [])
    if cat_comments:
        for c in reversed(cat_comments[-50:]):
            name = c.get("user") or "Anonymous"
            text = c.get("text")
            ts = c.get("timestamp")
            try:
                short_ts = datetime.fromisoformat(ts).strftime("%Y-%m-%d %H:%M")
            except Exception:
                short_ts = ts
            st.markdown(f"**{name}** _{short_ts}_")
            st.write(text)
            st.markdown("---")
    else:
        st.write("No comments yet — be the first! 😄")

    if st.session_state.user:
        with st.form("comment_form_home"):
            comment_text = st.text_area("Write a comment", height=80)
            comment_submit = st.form_submit_button("Post comment")
            if comment_submit:
                if not comment_text.strip():
                    st.error("Please write something to post.")
                else:
                    display_name = users.get(st.session_state.user, {}).get("name") or st.session_state.user
                    add_comment(cur_cat, display_name, comment_text.strip())
                    st.success("Comment posted!")
                    st.rerun()
    else:
        st.info("You must be logged in to post comments. Please login or register.")

    st.markdown("---")
    st.write("Tip: Click a category card to open that category (then use Back to Home to return). Enjoy! 🎉")

# -------------------------
# CATEGORY PAGE
# -------------------------
def category_page():
    cat = st.session_state.selected_category
    if cat not in all_news:
        st.error("Category not found.")
        st.session_state.page = "home"
        st.rerun()
        return

    # Top bar for category page
    col1, col2, col3 = st.columns([1, 6, 1])
    with col1:
        if st.button("Back to Home"):
            st.session_state.page = "home"
            st.session_state.selected_category = None
            st.rerun()
    with col2:
        st.markdown(f"## 😂 Funny News — {cat}")
    with col3:
        if st.session_state.user:
            st.markdown(f"**Signed in:** {users.get(st.session_state.user, {}).get('name') or st.session_state.user}")

    # Show a random headline from this category (if not already stored)
    last = st.session_state.get("_last_random", None)
    if not last or last[0] != cat:
        headline = random.choice(all_news[cat])
        st.session_state._last_random = (cat, headline)
        last = st.session_state._last_random

    # Display the headline
    _, headline = last
    st.markdown(f"<div class='headline'>📰 {headline}</div>", unsafe_allow_html=True)
    st.write(f"Category: **{cat}**")

    st.markdown("---")

    # Button to get another random headline from same category
    if st.button("Another random from this category"):
        headline = random.choice(all_news[cat])
        st.session_state._last_random = (cat, headline)
        st.rerun()

    st.markdown("---")

    # Comments section for this category
    st.markdown("### 💬 Comments")
    cur_cat = cat
    cat_comments = comments.get(cur_cat, [])
    if cat_comments:
        for c in reversed(cat_comments[-50:]):
            name = c.get("user") or "Anonymous"
            text = c.get("text")
            ts = c.get("timestamp")
            try:
                short_ts = datetime.fromisoformat(ts).strftime("%Y-%m-%d %H:%M")
            except Exception:
                short_ts = ts
            st.markdown(f"**{name}** _{short_ts}_")
            st.write(text)
            st.markdown("---")
    else:
        st.write("No comments yet — be the first! 😄")

    if st.session_state.user:
        with st.form("comment_form_cat"):
            comment_text = st.text_area("Write a comment", height=80)
            comment_submit = st.form_submit_button("Post comment")
            if comment_submit:
                if not comment_text.strip():
                    st.error("Please write something to post.")
                else:
                    display_name = users.get(st.session_state.user, {}).get("name") or st.session_state.user
                    add_comment(cur_cat, display_name, comment_text.strip())
                    st.success("Comment posted!")
                    st.rerun()
    else:
        st.info("You must be logged in to post comments. Please login or register.")

# -------------------------
# ROUTER
# -------------------------
def router():
    if st.session_state.page == "login":
        login_page()
    elif st.session_state.page == "register":
        register_page()
    elif st.session_state.page == "home":
        # home requires login
        if st.session_state.user:
            home_page()
        else:
            st.warning("Please login to view the news.")
            st.session_state.page = "login"
            st.rerun()
    elif st.session_state.page == "category":
        if st.session_state.user:
            category_page()
        else:
            st.warning("Please login to view the news.")
            st.session_state.page = "login"
            st.rerun()
    else:
        st.session_state.page = "login"
        st.rerun()

# run
if __name__ == "__main__":
    router()
