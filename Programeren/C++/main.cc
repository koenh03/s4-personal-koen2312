#include <algorithm>
#include <iostream>
#include <fstream>
#include <vector>
#include <map>

int main(){
    
    std::string file_name = "dark-knight.txt";
    std::fstream file(file_name, std::ios::in);
    //Opent de file

    if (!file.is_open())
    {
        //Als niet open laat error zien
        std::cerr << "Failed to open file: " << file_name << std::endl;
        return 1;
    }
    
    std::vector<char> buffer((std::istreambuf_iterator<char>(file)), std::istreambuf_iterator<char>());
    //Leest bestand en zt in een vector
    file.close();

    std::cout << "Aantal karakters in het bestand: " << buffer.size() << std::endl;
    //Telt hoeveel karakters in het bestand staan.

    int line_count = std::count(buffer.begin(), buffer.end(), '\n');
    //Telt hoeveel regels er zijn in het bestand.

    std::cout << "Aantal regels in het bestand: " << line_count << std::endl;

    int alphabatic = std::count_if(buffer.begin(), buffer.end(), [](char c) { return std::isalpha(c); });
    //Telt hoeveel karakters er zijn (a-z)

    std::cout << "Alphabetische karakters in het bestand: " << alphabatic << std::endl;

    int is_only_alphabatic = std::count_if(buffer.begin(), buffer.end(), [](char c) { return std::isalpha(c) || std::ispunct(c); });
    //Controleert of er letters of leestekens zijn.
    std::cout << "Heeft het bestand alphabetische karakters? " << (is_only_alphabatic ? "Ja" : "Nee") << std::endl;

    std::transform(buffer.begin(), buffer.end(), buffer.begin(), [](unsigned char c){ return std::tolower(c);});
    //Maakt de volledige tekst naar kleingeschreven letters.

    std::map<char, int> letter_count;
    //Houdt het aantal keren bij dat een letter voor komt
    std::for_each(buffer.begin(), buffer.end(), [&letter_count](char c){
        if (std::isalpha(c)) {
            letter_count[c]++;
        } 
    });
    //Voor elk alfabetich letter dat voor komt gaat teller omhoog.

    std::cout << "Hoe vaak komt elke letter voor:" << std::endl;
    for (auto &[letter, count] : letter_count)
    {
        std::cout << "Letter: " << letter << " Nummer: " << count << std::endl;
    }
    //Zet de map om naar een vector van twee ["letters:", "Aantal"]

    std::vector<std::pair<char, int>> sorted_letters(letter_count.begin(), letter_count.end());

    std::sort(sorted_letters.begin(), sorted_letters.end(), [](const std::pair<char, int> &a, const std::pair<char, int> &b) { return a.second > b.second; });

    std::cout << "Gesorteert op letter: " << std::endl;
    for (auto &[letter, count] : sorted_letters)
    {
        std::cout << "Letter: " << letter << " Nummer: " << count << std::endl;
    }
    //Zet de map om naar een vector van twee ["letters:", "Aantal"]


    std::string buffer_string(buffer.begin(), buffer.end());

    std::map<std::string, int> word_count;
    // Zet de tekst om naar een string en maakt een map om woorden en hun aantallen bij te houden.

    std::string word;

    std::for_each(buffer_string.begin(), buffer_string.end(), [&word, &word_count](char c){
        if (std::isalpha(c)) {
            word += c;
        } else {
        if (!word.empty()) {
            word_count[word]++;
            word.clear();
        }
    } });
    //Bouwt een woord op als het alfabetisch is.
    //Als het een scheidingsteken is (zoals spatie of punt), wordt het opgebouwde woord in de map gezet.

    std::vector<std::pair<std::string, int>> sorted_words(word_count.begin(), word_count.end());

    std::sort(sorted_words.begin(), sorted_words.end(), [](const std::pair<std::string, int> &a, const std::pair<std::string, int> &b) { return a.second > b.second; });
    //Zet de woorden in een vector en sorteert ze op meest voorkomende woorden.

    std::cout << "Top 10 meeste woorden in bestand: " << std::endl;
    for (int i = 0; i < 10; ++i)
    {
        std::cout << "Woord: " << sorted_words[i].first << " | Nummer: " << sorted_words[i].second << std::endl;
    }
    //Print de top 10 woorden met hun frequentie.

    return 0;

}