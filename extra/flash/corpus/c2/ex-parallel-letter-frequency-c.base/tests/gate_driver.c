// canary: sprint-corpus-3318262b-66d9-4623-960b-987f70c9c4e0
// The gate driver: calls the functions with each case, each in its own process, and prints the
// raw result; tests/check.py judges. Do not edit.
#define _POSIX_C_SOURCE 200809L
#include <inttypes.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

#include "../parallel_letter_frequency.h"

static int result_fd = -1;

static void fail(const char *why) {
    char buf[512];
    int n = snprintf(buf, sizeof buf, "{\"x\":\"%s\"}", why);
    if (write(result_fd, buf, (size_t)n) < 0) { _exit(3); }
    _exit(2);
}

static void emit_str(FILE *f, const char *s) {
    if (!s) { fputs("null", f); return; }
    fputc('"', f);
    for (const unsigned char *p = (const unsigned char *)s; *p; p++) {
        if (*p == '"' || *p == '\\') { fputc('\\', f); fputc(*p, f); }
        else if (*p < 0x20) { fprintf(f, "\\u%04x", *p); }
        else { fputc(*p, f); }
    }
    fputc('"', f);
}

static void emit1(FILE *f, int64_t v) {
    fprintf(f, "%" PRId64, v);
}
static void emit0(FILE *f, ex_map_int v) {
    if (v.len && (!v.keys || !v.values)) { fail("map with a length and no entries"); }
    fputc('{', f);
    for (size_t i = 0; i < v.len; i++) { if (i) fputc(',', f); emit_str(f, v.keys[i]); fputc(':', f); emit1(f, v.values[i]); }
    fputc('}', f);
}

static void case0(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case1(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"a"}, 1}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case2(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"bbcccd"}, 1}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case3(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"e", "f"}, 2}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case4(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"ggh", "hhi"}, 2}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case5(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"m", "M"}, 2}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case6(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"   ", "\011", "\015\012"}, 3}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case7(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"!", "\?", ";", ",", "."}, 5}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case8(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"1", "2", "3", "4", "5", "6", "7", "8", "9"}, 9}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case9(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"\346\234\254", "\317\206", "\343\201\273", "\303\270"}, 4}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case10(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"There, peeping among the cloud-wrack above a dark tower high up in the mountains, Sam saw a white star twinkle for a while. The beauty of it smote his heart, as he looked up out of the forsaken land, and hope returned to him. For like a shaft, clear and cold, the thought pierced him that in the end, the shadow was only a small and passing thing: there was light and high beauty forever beyond its reach."}, 1}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case11(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"I am a sick man.... I am a spiteful man. I am an unattractive man.\012I believe my liver is diseased. However, I know nothing at all about my disease, and do not\012know for certain what ails me. I don't consult a doctor for it,\012and never have, though I have a respect for medicine and doctors.\012Besides, I am extremely superstitious, sufficiently so to respect medicine,\012anyway (I am well-educated enough not to be superstitious, but I am superstitious).\012No, I refuse to consult a doctor from spite.\012That you probably will not understand. Well, I understand it, though.\012Of course, I can't explain who it is precisely that I am mortifying in this case by my spite:\012I am perfectly well aware that I cannot \"pay out\" the doctors by not consulting them;\012I know better than anyone that by all this I am only injuring myself and no one else.\012But still, if I don't consult a doctor it is from spite.\012My liver is bad, well - let it get worse!\012I have been going on like that for a long time - twenty years. Now I am forty.\012I used to be in the government service, but am no longer.\012I was a spiteful official. I was rude and took pleasure in being so.\012I did not take bribes, you see, so I was bound to find a recompense in that, at least.\012(A poor jest, but I will not scratch it out. I wrote it thinking it would sound very witty;\012but now that I have seen myself that I only wanted to show off in a despicable way -\012I will not scratch it out on purpose!) When petitioners used to come for\012information to the table at which I sat, I used to grind my teeth at them,\012and felt intense enjoyment when I succeeded in making anybody unhappy.\012I almost did succeed. For the most part they were all timid people - of course,\012they were petitioners. But of the uppish ones there was one officer in particular\012I could not endure. He simply would not be humble, and clanked his sword in a disgusting way.\012I carried on a feud with him for eighteen months over that sword. At last I got the better of him.\012He left off clanking it. That happened in my youth, though. But do you know,\012gentlemen, what was the chief point about my spite\? Why, the whole point,\012the real sting of it lay in the fact that continually, even in the moment of the acutest spleen,\012I was inwardly conscious with shame that I was not only not a spiteful but not even an embittered man,\012that I was simply scaring sparrows at random and amusing myself by it.\012I might foam at the mouth, but bring me a doll to play with, give me a cup of tea with sugar in it,\012and maybe I should be appeased. I might even be genuinely touched,\012though probably I should grind my teeth at myself afterwards and lie awake at night with shame for\012months after. That was my way. I was lying when I said just now that I was a spiteful official.\012I was lying from spite. I was simply amusing myself with the petitioners and with the officer,\012and in reality I never could become spiteful. I was conscious every moment in myself of many,\012very many elements absolutely opposite to that. I felt them positively swarming in me,\012these opposite elements. I knew that they had been swarming in me all my life and craving some outlet from me,\012but I would not let them, would not let them, purposely would not let them come out.\012They tormented me till I was ashamed: they drove me to convulsions and - sickened me, at last,\012how they sickened me!", "Gentlemen, I am joking, and I know myself that my jokes are not brilliant\012,but you know one can take everything as a joke. I am, perhaps, jesting against the grain.\012Gentlemen, I am tormented by questions; answer them for me. You, for instance, want to cure men of their\012old habits and reform their will in accordance with science and good sense.\012But how do you know, not only that it is possible, but also that it is\012desirable to reform man in that way\? And what leads you to the conclusion that man's\012inclinations need reforming\? In short, how do you know that such a reformation will be a benefit to man\?\012And to go to the root of the matter, why are you so positively convinced that not to act against\012his real normal interests guaranteed by the conclusions of reason and arithmetic is certainly always\012advantageous for man and must always be a law for mankind\? So far, you know,\012this is only your supposition. It may be the law of logic, but not the law of humanity.\012You think, gentlemen, perhaps that I am mad\? Allow me to defend myself. I agree that man\012is pre-eminently a creative animal, predestined to strive consciously for an object and to engage in engineering -\012that is, incessantly and eternally to make new roads, wherever\012they may lead. But the reason why he wants sometimes to go off at a tangent may just be that he is\012predestined to make the road, and perhaps, too, that however stupid the \"direct\"\012practical man may be, the thought sometimes will occur to him that the road almost always does lead\012somewhere, and that the destination it leads to is less important than the process\012of making it, and that the chief thing is to save the well-conducted child from despising engineering,\012and so giving way to the fatal idleness, which, as we all know,\012is the mother of all the vices. Man likes to make roads and to create, that is a fact beyond dispute.\012But why has he such a passionate love for destruction and chaos also\?\012Tell me that! But on that point I want to say a couple of words myself. May it not be that he loves\012chaos and destruction (there can be no disputing that he does sometimes love it)\012because he is instinctively afraid of attaining his object and completing the edifice he is constructing\?\012Who knows, perhaps he only loves that edifice from a distance, and is by no means\012in love with it at close quarters; perhaps he only loves building it and does not want to live in it,\012but will leave it, when completed, for the use of les animaux domestiques -\012such as the ants, the sheep, and so on. Now the ants have quite a different taste.\012They have a marvellous edifice of that pattern which endures for ever - the ant-heap.\012With the ant-heap the respectable race of ants began and with the ant-heap they will probably end,\012which does the greatest credit to their perseverance and good sense. But man is a frivolous and\012incongruous creature, and perhaps, like a chess player, loves the process of the game, not the end of it.\012And who knows (there is no saying with certainty), perhaps the only goal on earth\012to which mankind is striving lies in this incessant process of attaining, in other words,\012in life itself, and not in the thing to be attained, which must always be expressed as a formula,\012as positive as twice two makes four, and such positiveness is not life, gentlemen,\012but is the beginning of death.", "But these are all golden dreams. Oh, tell me, who was it first announced,\012who was it first proclaimed, that man only does nasty things because he does not know his own interests;\012and that if he were enlightened, if his eyes were opened to his real normal interests,\012man would at once cease to do nasty things, would at once become good and noble because,\012being enlightened and understanding his real advantage, he would see his own advantage in the\012good and nothing else, and we all know that not one man can, consciously, act against his own interests,\012consequently, so to say, through necessity, he would begin doing good\? Oh, the babe! Oh, the pure,\012innocent child! Why, in the first place, when in all these thousands of years has there been a time\012when man has acted only from his own interest\? What is to be done with the millions of facts that bear\012witness that men, consciously, that is fully understanding their real interests, have left them in the\012background and have rushed headlong on another path, to meet peril and danger,\012compelled to this course by nobody and by nothing, but, as it were, simply disliking the beaten track,\012and have obstinately, wilfully, struck out another difficult, absurd way, seeking it almost in the darkness.\012So, I suppose, this obstinacy and perversity were pleasanter to them than any advantage....\012Advantage! What is advantage\? And will you take it upon yourself to define with perfect accuracy in what the\012advantage of man consists\? And what if it so happens that a man's advantage, sometimes, not only may,\012but even must,  consist in his desiring in certain cases what is harmful to himself and not advantageous.\012And if so, if there can be such a case, the whole principle falls into dust. What do you think -\012are there such cases\? You laugh; laugh away, gentlemen, but only answer me: have man's advantages been\012reckoned up with perfect certainty\? Are there not some which not only have not been included but cannot\012possibly be included under any classification\? You see, you gentlemen have, to the best of my knowledge,\012taken your whole register of human advantages from the averages of statistical figures and\012politico-economical formulas. Your advantages are prosperity, wealth, freedom, peace - and so on, and so on.\012So that the man who should, for instance, go openly and knowingly in opposition to all that list would to your thinking,\012and indeed mine, too, of course, be an obscurantist or an absolute madman: would not he\? But, you know, this is\012what is surprising: why does it so happen that all these statisticians,  sages and lovers of humanity,\012when they reckon up human advantages invariably leave out one\? They don't even take it into their reckoning\012in the form in which it should be taken, and the whole reckoning depends upon that. It would be no greater matter,\012they would simply have to take it, this advantage, and add it to the list. But the trouble is, that this strange\012advantage does not fall under any classification and is not in place in any list. I have a friend for instance ...\012Ech! gentlemen, but of course he is your friend, too; and indeed there is no one, no one to whom he is not a friend!", "Yes, but here I come to a stop! Gentlemen, you must excuse me for being over-philosophical;\012it's the result of forty years underground! Allow me to indulge my fancy. You see, gentlemen, reason is an excellent thing,\012there's no disputing that, but reason is nothing but reason and satisfies only the rational side of man's nature,\012while will is a manifestation of the whole life, that is, of the whole human life including reason and all the impulses.\012And although our life, in this manifestation of it, is often worthless, yet it is life and not simply extracting square roots.\012Here I, for instance, quite naturally want to live, in order to satisfy all my capacities for life, and not simply my capacity\012for reasoning, that is, not simply one twentieth of my capacity for life. What does reason know\? Reason only knows what it has\012succeeded in learning (some things, perhaps, it will never learn; this is a poor comfort, but why not say so frankly\?)\012and human nature acts as a whole, with everything that is in it, consciously or unconsciously, and, even it if goes wrong, it lives.\012I suspect, gentlemen, that you are looking at me with compassion; you tell me again that an enlightened and developed man,\012such, in short, as the future man will be, cannot consciously desire anything disadvantageous to himself, that that can be proved mathematically.\012I thoroughly agree, it can - by mathematics. But I repeat for the hundredth time, there is one case, one only, when man may consciously, purposely,\012desire what is injurious to himself, what is stupid, very stupid - simply in order to have the right to desire for himself even what is very stupid\012and not to be bound by an obligation to desire only what is sensible. Of course, this very stupid thing, this caprice of ours, may be in reality,\012gentlemen, more advantageous for us than anything else on earth, especially in certain cases. And in particular it may be more advantageous than\012any advantage even when it does us obvious harm, and contradicts the soundest conclusions of our reason concerning our advantage -\012for in any circumstances it preserves for us what is most precious and most important - that is, our personality, our individuality.\012Some, you see, maintain that this really is the most precious thing for mankind; choice can, of course, if it chooses, be in agreement\012with reason; and especially if this be not abused but kept within bounds. It is profitable and some- times even praiseworthy.\012But very often, and even most often, choice is utterly and stubbornly opposed to reason ... and ... and ... do you know that that,\012too, is profitable, sometimes even praiseworthy\? Gentlemen, let us suppose that man is not stupid. (Indeed one cannot refuse to suppose that,\012if only from the one consideration, that, if man is stupid, then who is wise\?) But if he is not stupid, he is monstrously ungrateful!\012Phenomenally ungrateful. In fact, I believe that the best definition of man is the ungrateful biped. But that is not all, that is not his worst defect;\012his worst defect is his perpetual moral obliquity, perpetual - from the days of the Flood to the Schleswig-Holstein period."}, 4}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case12(FILE *cardgenStream) {
    ex_map_int cardgenValue = calculate_frequencies(((ex_list_string){(char *[]){"abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc", "abbccc"}, 50}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}

static const struct { const char *id; void (*run)(FILE *); } cases[] = {
    {"p001", case0},
    {"p002", case1},
    {"p003", case2},
    {"p004", case3},
    {"p005", case4},
    {"p006", case5},
    {"p007", case6},
    {"p008", case7},
    {"p009", case8},
    {"p010", case9},
    {"p011", case10},
    {"p012", case11},
    {"p013", case12},
};

int main(void) {
    for (size_t i = 0; i < sizeof cases / sizeof cases[0]; i++) {
        int fds[2];
        if (pipe(fds) != 0) { return 1; }
        fflush(stdout);
        pid_t pid = fork();
        if (pid < 0) { return 1; }
        if (pid == 0) {
            close(fds[0]);
            result_fd = fds[1];
            dup2(2, 1);
            char *buf = NULL;
            size_t len = 0;
            FILE *f = open_memstream(&buf, &len);
            if (!f) { _exit(3); }
            cases[i].run(f);
            fclose(f);
            size_t off = 0;
            while (off < len) {
                ssize_t w = write(result_fd, buf + off, len - off);
                if (w <= 0) { _exit(3); }
                off += (size_t)w;
            }
            _exit(0);
        }
        close(fds[1]);
        char *res = NULL;
        size_t n = 0, cap = 0;
        char chunk[4096];
        ssize_t got;
        while ((got = read(fds[0], chunk, sizeof chunk)) > 0) {
            if (n + (size_t)got + 1 > cap) { cap = (n + (size_t)got + 1) * 2; res = realloc(res, cap); if (!res) { return 1; } }
            memcpy(res + n, chunk, (size_t)got);
            n += (size_t)got;
        }
        close(fds[0]);
        int st = 0;
        waitpid(pid, &st, 0);
        if (n > 0 && WIFEXITED(st) && (WEXITSTATUS(st) == 0 || WEXITSTATUS(st) == 2)) {
            res[n] = 0;
            printf("@@case %s %s\n", cases[i].id, res);
        } else if (WIFSIGNALED(st)) {
            printf("@@case %s {\"x\":\"killed by signal %d\"}\n", cases[i].id, WTERMSIG(st));
        } else {
            printf("@@case %s {\"x\":\"exited with status %d and no result\"}\n", cases[i].id, WIFEXITED(st) ? WEXITSTATUS(st) : -1);
        }
        free(res);
    }
    return 0;
}
