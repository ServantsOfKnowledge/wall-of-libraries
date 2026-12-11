"""Hand-picked list of libraries for the Wall. Writes data/libraries.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city or building level. Event months are the usual month; `when` is only set where a dated
announcement was checked. Ongoing ways to take part have no month.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

OPEN = E('Open to readers', 'open')
VISIT = E('Historic hall open to visitors', 'open')

A = [
 # South Asia
 ('nli', 'National Library of India', 'national', 'Kolkata', 'India', SA, 22.5340, 88.3290, 1836, 'https://www.nationallibrary.gov.in',
  'India’s largest library, in the Belvedere Estate, grown from the Calcutta Public Library of 1836.', [OPEN, E('Exhibitions and talks', 'exhibition')]),
 ('asiatic-kol', 'The Asiatic Society', 'research', 'Kolkata', 'India', SA, 22.5530, 88.3510, 1784, 'https://asiaticsocietykolkata.org',
  'Founded by William Jones; its library holds manuscripts in Sanskrit, Persian, Arabic and many Indian languages.', [E('Library and museum open to members and researchers', 'open')]),
 ('asb', 'Asiatic Society of Mumbai', 'research', 'Mumbai', 'India', SA, 18.9322, 72.8364, 1804, 'https://www.asiaticsociety.org.in',
  'A library of rare books, maps and manuscripts in the Town Hall, with its famous steps.', [OPEN, E('Digitised rare books online', 'online')]),
 ('khuda', 'Khuda Bakhsh Oriental Library', 'research', 'Patna', 'India', SA, 25.6200, 85.1580, 1891, None,
  'Persian and Arabic manuscripts, Mughal paintings and rare books, opened to the public by Khuda Bakhsh.', [OPEN]),
 ('raza', 'Rampur Raza Library', 'research', 'Rampur', 'India', SA, 28.8100, 79.0250, 1774, 'https://razalibrary.gov.in',
  'Manuscripts, miniatures and calligraphy collected by the Nawabs of Rampur, in the Hamid Manzil palace.', [E('Library and gallery open to visitors', 'open')]),
 ('sarasvati', 'Sarasvati Mahal Library', 'research', 'Thanjavur', 'India', SA, 10.7905, 79.1370, None, None,
  'Palm-leaf and paper manuscripts in Tamil, Sanskrit, Marathi and Telugu, built up by the Nayak and Maratha rulers of Thanjavur.', [E('Museum of manuscripts open to visitors', 'open')]),
 ('rmrl', 'Roja Muthiah Research Library', 'research', 'Chennai', 'India', SA, 12.9860, 80.2440, 1994, 'https://www.rmrl.in',
  'A research library of Tamil books, periodicals and ephemera, digitised with partners around the world.', [E('Research access to Tamil collections', 'open')]),
 ('connemara', 'Connemara Public Library', 'public', 'Chennai', 'India', SA, 13.0694, 80.2569, 1896, None,
  'One of India’s four national depository libraries, in an Indo-Saracenic hall next to the Government Museum.', [OPEN]),
 ('kscl', 'Kerala State Central Library', 'public', 'Thiruvananthapuram', 'India', SA, 8.5020, 76.9500, 1829, None,
  'Kerala’s first public library, at the heart of the state where nearly every village has a reading room.', [OPEN]),
 ('scl-blr', 'State Central Library, Bengaluru', 'public', 'Bengaluru', 'India', SA, 12.9760, 77.5940, 1915, None,
  'The red Seshadri Iyer Memorial Hall in Cubbon Park, with a children’s library alongside.', [OPEN]),
 ('nlsiu', 'Narayana Rao Melgiri National Law Library, NLSIU', 'academic', 'Bengaluru', 'India', SA, 12.9531, 77.5142, 2005, 'https://www.nls.ac.in',
  'The library of the National Law School of India University in Nagarbhavi, among India’s largest law libraries, recently rebuilt to seat 600 readers.', [OPEN]),
 ('dpl', 'Delhi Public Library', 'public', 'Delhi', 'India', SA, 28.6560, 77.2270, 1951, 'https://dpl.gov.in',
  'A public library system for Delhi, started with UNESCO, with branches and mobile vans across the city.', [OPEN, E('Mobile library vans', 'open')]),
 ('ndli', 'National Digital Library of India', 'digital', 'Kharagpur', 'India', SA, 22.3149, 87.3105, None, 'https://ndl.iitkgp.ac.in',
  'A national search portal for digital books, theses and lectures, run by IIT Kharagpur.', [E('Search and read online', 'online')]),
 ('rekhta', 'Rekhta', 'digital', 'Noida', 'India', SA, 28.5355, 77.3910, 2013, 'https://www.rekhta.org',
  'A digital library of Urdu poetry and prose, with tens of thousands of scanned books.', [E('Jashn-e-Rekhta, a festival of Urdu, in Delhi', 'festival', 12), E('Read and listen online', 'online')]),
 ('sok', 'Servants of Knowledge', 'digital', 'Bengaluru', 'India', SA, 12.9716, 77.5946, None, 'https://servantsofknowledge.in',
  'Scans books and journals in Indian languages with partner libraries and puts them on the Internet Archive.', [E('Scanning drives with libraries and volunteers', 'volunteer'), E('Collections on the Internet Archive', 'online', u='https://archive.org/details/servantsofknowledge')]),
 ('pdl', 'Panjab Digital Library', 'digital', 'Chandigarh', 'India', SA, 30.7333, 76.7794, 2003, 'https://www.panjabdigilib.org',
  'Digitises Punjabi manuscripts, books, newspapers and photographs, many in Gurmukhi and Shahmukhi.', [E('Read digitised manuscripts online', 'online')]),
 ('storyweaver', 'StoryWeaver', 'digital', 'Bengaluru', 'India', SA, 12.9350, 77.6250, 2015, 'https://storyweaver.org.in',
  'A free digital library of children’s picture books from Pratham Books, in hundreds of languages.', [E('Read, translate or make a children’s story', 'volunteer')]),
 ('jaffna', 'Jaffna Public Library', 'public', 'Jaffna', 'Sri Lanka', SA, 9.6620, 80.0110, 1933, None,
  'Burned in 1981 with nearly 100,000 Tamil books and manuscripts, and rebuilt and reopened in 2003.', [OPEN]),
 ('noolaham', 'Noolaham Foundation', 'digital', 'Sri Lanka', 'Sri Lanka', SA, 7.87, 80.77, 2005, 'https://noolahamfoundation.org',
  'The largest digital library of Sri Lankan Tamil books, periodicals and documents.', [E('Read the digital library', 'online', u='https://noolaham.org')]),
 ('mpp', 'Madan Puraskar Pustakalaya', 'research', 'Lalitpur', 'Nepal', SA, 27.6760, 85.3170, 1955, 'https://www.mpp.org.np',
  'The largest collection of Nepali-language books, periodicals and photographs.', [OPEN, E('Nepali periodicals and photographs online', 'online')]),
 ('ppl', 'Punjab Public Library', 'public', 'Lahore', 'Pakistan', SA, 31.5690, 74.3090, 1884, None,
  'A Mughal-era building on the Mall in Lahore, with rare books and manuscripts.', [OPEN]),

 # East and Southeast Asia
 ('ndl', 'National Diet Library', 'national', 'Tokyo', 'Japan', EA, 35.6780, 139.7440, 1948, 'https://www.ndl.go.jp',
  'Japan’s national library, beside the parliament, with a large digital collection.', [OPEN, E('NDL Digital Collections online', 'online', u='https://dl.ndl.go.jp')]),
 ('nlc', 'National Library of China', 'national', 'Beijing', 'China', EA, 39.9430, 116.3220, 1909, 'https://www.nlc.cn',
  'One of the largest libraries in the world, with oracle bones and Dunhuang manuscripts.', [OPEN, E('Exhibitions of rare books', 'exhibition')]),
 ('tianyi', 'Tianyi Pavilion', 'research', 'Ningbo', 'China', EA, 29.8730, 121.5380, 1561, 'https://www.tianyige.com.cn/',
  'The oldest surviving private library in China, built by the Ming official Fan Qin.', [E('Library and gardens open to visitors', 'open')]),
 ('hkcl', 'Hong Kong Central Library', 'public', 'Hong Kong', 'China', EA, 22.2800, 114.1890, 2001, 'https://www.hkpl.gov.hk',
  'The main library of Hong Kong’s public library network, on Victoria Park.', [OPEN]),
 ('nlk', 'National Library of Korea', 'national', 'Seoul', 'South Korea', EA, 37.4980, 127.0030, 1945, 'https://www.nl.go.kr',
  'Korea’s national library, with the national digital library and a children’s and youth library.', [OPEN]),
 ('nlb', 'National Library, Singapore', 'national', 'Singapore', 'Singapore', EA, 1.2976, 103.8544, None, 'https://www.nlb.gov.sg',
  'The national reference library on Victoria Street, heart of Singapore’s library network.', [OPEN, E('Exhibitions and talks', 'exhibition')]),
 ('perpusnas', 'Perpustakaan Nasional Republik Indonesia', 'national', 'Jakarta', 'Indonesia', EA, -6.1810, 106.8270, 1980, 'https://www.perpusnas.go.id',
  'Indonesia’s national library, in a 24-storey tower on Medan Merdeka.', [OPEN, E('Manuscript and rare book exhibitions', 'exhibition')]),

 # Europe
 ('bl', 'British Library', 'national', 'London', 'United Kingdom', EU, 51.5299, -0.1277, 1973, 'https://www.bl.uk',
  'The UK’s national library, with Magna Carta, the Gutenberg Bible and one of the largest sound archives anywhere.', [E('Exhibitions and events', 'exhibition'), E('Reading rooms with a free reader pass', 'open')]),
 ('bodleian', 'Bodleian Libraries', 'academic', 'Oxford', 'United Kingdom', EU, 51.7540, -1.2540, 1602, 'https://www.bodleian.ox.ac.uk',
  'Oxford University’s libraries, around the Radcliffe Camera and the Weston Library.', [E('Exhibitions at the Weston Library', 'exhibition'), E('Digital Bodleian online', 'online', u='https://digital.bodleian.ox.ac.uk')]),
 ('rylands', 'John Rylands Research Institute and Library', 'research', 'Manchester', 'United Kingdom', EU, 53.4805, -2.2490, 1900, 'https://www.library.manchester.ac.uk/rylands',
  'A neo-Gothic library on Deansgate, with papyri and early printed books.', [VISIT, E('Exhibitions', 'exhibition')]),
 ('lob', 'Library of Birmingham', 'public', 'Birmingham', 'United Kingdom', EU, 52.4796, -1.9086, 2013, None,
  'One of the largest public libraries in Europe, with the Shakespeare Memorial Room on its roof.', [OPEN]),
 ('tcd', 'Trinity College Library', 'academic', 'Dublin', 'Ireland', EU, 53.3440, -6.2560, 1592, 'https://www.tcd.ie/library',
  'Home of the Book of Kells and the Long Room.', [E('Book of Kells and the Long Room open to visitors', 'open')]),
 ('bnf', 'Bibliothèque nationale de France', 'national', 'Paris', 'France', EU, 48.8336, 2.3758, None, 'https://www.bnf.fr',
  'France’s national library, grown from the royal library, at the François-Mitterrand site and the restored Richelieu site.', [E('Exhibitions at Richelieu and François-Mitterrand', 'exhibition'), E('Gallica: millions of digitised documents', 'online', u='https://gallica.bnf.fr')]),
 ('dnb', 'Deutsche Nationalbibliothek', 'national', 'Leipzig', 'Germany', EU, 51.3220, 12.3970, 1912, 'https://www.dnb.de',
  'Germany’s national library, in Leipzig and Frankfurt, with the German Museum of Books and Writing.', [OPEN, E('German Museum of Books and Writing', 'exhibition')]),
 ('stuttgart', 'Stadtbibliothek Stuttgart', 'public', 'Stuttgart', 'Germany', EU, 48.7900, 9.1840, 2011, 'https://www.stadtbibliothek-stuttgart.de',
  'A white cube with a five-storey reading hall, open late every weekday.', [OPEN]),
 ('kb', 'KB, National Library of the Netherlands', 'national', 'The Hague', 'Netherlands', EU, 52.0810, 4.3270, 1798, 'https://www.kb.nl',
  'The Dutch national library, with Delpher, an online library of Dutch books and newspapers.', [OPEN, E('Delpher: Dutch newspapers and books online', 'online', u='https://www.delpher.nl')]),
 ('europeana', 'Europeana', 'digital', 'The Hague', 'Netherlands', EU, 52.0800, 4.3260, 2008, 'https://www.europeana.eu',
  'Europe’s digital library, bringing together millions of items from libraries, archives and museums.', [E('Europeana Transcribe: transcribe letters and diaries', 'volunteer', u='https://europeana.transcribathon.eu')]),
 ('onb', 'Austrian National Library', 'national', 'Vienna', 'Austria', EU, 48.2063, 16.3667, None, 'https://www.onb.ac.at',
  'The Habsburg court library, with the baroque State Hall in the Hofburg.', [E('State Hall and museums open to visitors', 'open')]),
 ('admont', 'Admont Abbey Library', 'religious', 'Admont', 'Austria', EU, 47.5740, 14.4610, 1776, None,
  'The largest monastic library hall in the world, in a Benedictine abbey in Styria.', [VISIT]),
 ('stgall', 'Abbey Library of Saint Gall', 'religious', 'St. Gallen', 'Switzerland', EU, 47.4233, 9.3772, None, 'https://www.stiftsbezirk.ch',
  'One of the oldest monastic libraries, with early medieval manuscripts and a rococo hall.', [VISIT, E('e-codices: manuscripts online', 'online', u='https://www.e-codices.ch')]),
 ('strahov', 'Strahov Library', 'religious', 'Prague', 'Czech Republic', EU, 50.0863, 14.3893, None, 'https://www.strahovskyklaster.cz',
  'The Theological and Philosophical Halls of a Premonstratensian monastery above Prague Castle.', [VISIT]),
 ('vatican', 'Vatican Apostolic Library', 'research', 'Vatican City', 'Vatican City', EU, 41.9045, 12.4545, 1475, 'https://www.vaticanlibrary.va',
  'The papal library: some 80,000 manuscripts, many now digitised.', [E('Digitised manuscripts online', 'online', u='https://digi.vatlib.it'), E('Open to qualified researchers', 'open')]),
 ('laurenziana', 'Biblioteca Medicea Laurenziana', 'research', 'Florence', 'Italy', EU, 43.7748, 11.2539, 1571, None,
  'The Medici library, in a building and reading room designed by Michelangelo.', [VISIT]),
 ('joanina', 'Biblioteca Joanina', 'academic', 'Coimbra', 'Portugal', EU, 40.2075, -8.4260, 1728, None,
  'The gilded baroque library of the University of Coimbra, built under King John V.', [VISIT]),
 ('bne', 'Biblioteca Nacional de España', 'national', 'Madrid', 'Spain', EU, 40.4238, -3.6900, 1712, 'https://www.bne.es',
  'Spain’s national library, on the Paseo de Recoletos, with a museum and exhibitions.', [E('Exhibitions and museum', 'exhibition'), E('Biblioteca Digital Hispánica online', 'online', u='https://bdh.bne.es')]),
 ('oodi', 'Helsinki Central Library Oodi', 'public', 'Helsinki', 'Finland', EU, 60.1738, 24.9380, 2018, 'https://oodihelsinki.fi',
  'A public library with sewing machines, 3D printers, music studios and a reading terrace opposite Parliament.', [E('Makerspaces and studios free to use', 'open')]),
 ('dokk1', 'Dokk1', 'public', 'Aarhus', 'Denmark', EU, 56.1530, 10.2140, 2015, 'https://dokk1.dk',
  'A library and citizens’ centre on the Aarhus waterfront.', [OPEN]),
 ('sthlm', 'Stockholm Public Library', 'public', 'Stockholm', 'Sweden', EU, 59.3433, 18.0545, 1928, 'https://biblioteket.stockholm.se',
  'Gunnar Asplund’s round rotunda of books.', [OPEN]),
 ('rsl', 'Russian State Library', 'national', 'Moscow', 'Russia', EU, 55.7516, 37.6087, 1862, 'https://www.rsl.ru',
  'Russia’s national library, one of the largest in the world, near the Kremlin.', [OPEN]),

 # North America
 ('loc', 'Library of Congress', 'national', 'Washington, DC', 'United States', NA, 38.8887, -77.0047, 1800, 'https://www.loc.gov',
  'The national library of the US and the largest library in the world.', [E('National Book Festival', 'festival', 8), E('By the People: transcribe historical documents', 'volunteer', u='https://crowd.loc.gov')]),
 ('folger', 'Folger Shakespeare Library', 'research', 'Washington, DC', 'United States', NA, 38.8892, -77.0029, 1932, 'https://www.folger.edu',
  'The world’s largest Shakespeare collection, by Capitol Hill.', [E('Shakespeare’s birthday celebration', 'festival', 4), E('Exhibitions and performances', 'exhibition')]),
 ('nypl', 'New York Public Library', 'public', 'New York', 'United States', NA, 40.7532, -73.9822, 1895, 'https://www.nypl.org',
  'The Stephen A. Schwarzman Building with its lions, and 90 branches across the city.', [E('Exhibitions and tours', 'exhibition'), E('Free library card for New York residents', 'open')]),
 ('schomburg', 'Schomburg Center for Research in Black Culture', 'research', 'New York (Harlem)', 'United States', NA, 40.8143, -73.9409, 1925, 'https://www.nypl.org/locations/schomburg',
  'A research library of the New York Public Library devoted to the African diaspora.', [E('Talks, exhibitions and festivals', 'talks')]),
 ('morgan', 'The Morgan Library & Museum', 'research', 'New York', 'United States', NA, 40.7492, -73.9814, 1924, 'https://www.themorgan.org',
  'J. P. Morgan’s library of manuscripts, drawings and early printed books.', [E('Exhibitions and concerts', 'exhibition')]),
 ('bpl', 'Boston Public Library', 'public', 'Boston', 'United States', NA, 42.3493, -71.0780, 1848, 'https://www.bpl.org',
  'The first large free municipal library in the US, with Bates Hall and its courtyard.', [E('Free art and architecture tours', 'open')]),
 ('harvard', 'Harvard Library', 'academic', 'Cambridge, MA', 'United States', NA, 42.3734, -71.1166, 1638, 'https://library.harvard.edu',
  'The oldest library in the US and the largest academic library in the world.', [E('Exhibitions at Houghton Library', 'exhibition')]),
 ('beinecke', 'Beinecke Rare Book & Manuscript Library', 'research', 'New Haven', 'United States', NA, 41.3112, -72.9273, 1963, 'https://beinecke.library.yale.edu',
  'Yale’s rare book library, with translucent marble walls and a Gutenberg Bible on show.', [E('Exhibition hall open to the public', 'exhibition')]),
 ('chicago', 'Chicago Public Library', 'public', 'Chicago', 'United States', NA, 41.8763, -87.6282, 1873, 'https://www.chipublib.org',
  'Born after the Great Fire of 1871 from books sent from Britain; the Harold Washington Library is its centre.', [OPEN]),
 ('seattle', 'Seattle Central Library', 'public', 'Seattle', 'United States', NA, 47.6067, -122.3325, 2004, 'https://www.spl.org',
  'A glass-and-steel library by OMA with a four-storey Books Spiral.', [OPEN]),
 ('ia', 'Internet Archive', 'digital', 'San Francisco', 'United States', NA, 37.7822, -122.4714, 1996, 'https://archive.org',
  'A non-profit library of the web (the Wayback Machine), books, films, music and software, and Open Library.', [E('Borrow books from Open Library', 'online', u='https://openlibrary.org'), E('Save a web page to the Wayback Machine', 'online', u='https://web.archive.org')]),
 ('hathi', 'HathiTrust', 'digital', 'Ann Arbor', 'United States', NA, 42.2808, -83.7430, 2008, 'https://www.hathitrust.org',
  'A shared digital library of research libraries, with millions of scanned volumes.', [E('Read public-domain volumes online', 'online')]),
 ('dpla', 'Digital Public Library of America', 'digital', 'Boston', 'United States', NA, 42.3601, -71.0589, 2013, 'https://dp.la',
  'Brings together digital collections from libraries, archives and museums across the US.', [E('Exhibitions and primary source sets online', 'online')]),
 ('bhl', 'Biodiversity Heritage Library', 'digital', 'Washington, DC', 'United States', NA, 38.8913, -77.0261, 2006, 'https://www.biodiversitylibrary.org',
  'An open library of natural history books and journals, from natural history museums and botanical gardens.', [E('Read and download online', 'online')]),
 ('pg', 'Project Gutenberg', 'digital', 'Online', 'United States', NA, 39.8, -98.6, 1971, 'https://www.gutenberg.org',
  'The oldest digital library: free ebooks of public-domain works, made by volunteers.', [E('Distributed Proofreaders: proofread a page a day', 'volunteer', u='https://www.pgdp.net')]),
 ('lfl', 'Little Free Library', 'community', 'Hudson, WI', 'United States', NA, 44.9750, -92.7570, 2009, 'https://littlefreelibrary.org',
  'Take a book, leave a book: a network of small book boxes outside homes in over 100 countries.', [E('Find a little library on the map, or build one', 'volunteer', u='https://littlefreelibrary.org/map/')]),
 ('lac', 'Library and Archives Canada', 'national', 'Ottawa', 'Canada', NA, 45.4170, -75.7080, 2004, 'https://library-archives.canada.ca',
  'Canada’s national library and archives, joined in 2004.', [E('Co-Lab: transcribe and tag collections', 'volunteer', u='https://co-lab.bac-lac.gc.ca')]),
 ('tpl', 'Toronto Public Library', 'public', 'Toronto', 'Canada', NA, 43.6717, -79.3868, 1883, 'https://www.torontopubliclibrary.ca',
  'One of the busiest public library systems in the world, centred on the Toronto Reference Library.', [OPEN]),
 ('calgary', 'Calgary Central Library', 'public', 'Calgary', 'Canada', NA, 51.0455, -114.0550, 2018, 'https://calgarylibrary.ca',
  'A wooden-arched library by Snøhetta, built over a light-rail line.', [OPEN]),

 # Latin America
 ('vasconcelos', 'Biblioteca Vasconcelos', 'public', 'Mexico City', 'Mexico', LA, 19.4470, -99.1520, 2006, 'https://bibliotecavasconcelos.gob.mx',
  'A “megabiblioteca” of hanging bookshelves in the north of the city.', [OPEN]),
 ('bnm', 'Biblioteca Nacional de México', 'national', 'Mexico City', 'Mexico', LA, 19.3180, -99.1840, 1867, 'https://www.bnm.unam.mx',
  'Mexico’s national library, run by UNAM in the university’s cultural centre.', [OPEN]),
 ('bnjm', 'Biblioteca Nacional José Martí', 'national', 'Havana', 'Cuba', LA, 23.1210, -82.3860, 1901, None,
  'Cuba’s national library, on the Plaza de la Revolución.', [OPEN]),
 ('arango', 'Biblioteca Luis Ángel Arango', 'public', 'Bogotá', 'Colombia', LA, 4.5970, -74.0730, 1958, 'https://www.banrepcultural.org/bogota/biblioteca-luis-angel-arango',
  'The central bank’s library in La Candelaria, one of the most visited in Latin America, with a concert hall.', [OPEN, E('Concerts in its concert hall', 'talks')]),
 ('biblioburro', 'Biblioburro', 'community', 'La Gloria', 'Colombia', LA, 8.6190, -73.8030, None, None,
  'Teacher Luis Soriano’s donkey library, carrying books to children in villages of northern Colombia.', [E('Books by donkey to rural villages', 'open')]),
 ('bnp', 'Biblioteca Nacional del Perú', 'national', 'Lima', 'Peru', LA, -12.0880, -77.0040, 1821, 'https://www.bnp.gob.pe',
  'Founded by José de San Martín in the year of Peru’s independence.', [OPEN]),
 ('bnb', 'Biblioteca Nacional do Brasil', 'national', 'Rio de Janeiro', 'Brazil', LA, -22.9097, -43.1750, 1810, 'https://www.gov.br/bn',
  'Grown from the Portuguese royal library brought to Rio in 1810; the largest library in Latin America.', [E('Guided tours', 'open'), E('BNDigital and the Hemeroteca Digital online', 'online', u='https://bndigital.bn.gov.br')]),
 ('rgpl', 'Real Gabinete Português de Leitura', 'research', 'Rio de Janeiro', 'Brazil', LA, -22.9050, -43.1820, 1837, None,
  'A neo-Manueline reading room with the largest collection of Portuguese books outside Portugal.', [VISIT]),
 ('bnmm', 'Biblioteca Nacional Mariano Moreno', 'national', 'Buenos Aires', 'Argentina', LA, -34.5843, -58.3970, 1810, 'https://www.bn.gov.ar',
  'Argentina’s national library, once directed by Jorge Luis Borges.', [OPEN, E('Exhibitions and talks', 'talks')]),
 ('bncl', 'Biblioteca Nacional de Chile', 'national', 'Santiago', 'Chile', LA, -33.4420, -70.6460, 1813, 'https://www.bibliotecanacional.gob.cl',
  'Chile’s national library on the Alameda, with Memoria Chilena online.', [OPEN, E('Memoria Chilena online', 'online', u='https://www.memoriachilena.gob.cl')]),

 # Africa and the Middle East
 ('alexandrina', 'Bibliotheca Alexandrina', 'research', 'Alexandria', 'Egypt', AF, 31.2089, 29.9092, 2002, 'https://www.bibalex.org',
  'A library and cultural centre on the Mediterranean, near the site of the ancient Library of Alexandria.', [E('Museums, exhibitions and planetarium', 'exhibition')]),
 ('qarawiyyin', 'Library of al-Qarawiyyin', 'religious', 'Fez', 'Morocco', AF, 34.0646, -4.9733, None, None,
  'One of the oldest working libraries in the world, at the al-Qarawiyyin mosque and university, restored in 2016.', [E('Reading room for researchers', 'open')]),
 ('haidara', 'Mamma Haidara Library', 'research', 'Timbuktu', 'Mali', AF, 16.7735, -3.0074, None, 'https://savamadci.org/',
  'A family library of Timbuktu manuscripts; its librarians smuggled hundreds of thousands of manuscripts to safety in 2012.', [E('Timbuktu manuscripts online on Google Arts & Culture', 'online', u='https://artsandculture.google.com/project/mali-magic')]),
 ('nlsa', 'National Library of South Africa', 'national', 'Cape Town', 'South Africa', AF, -33.9260, 18.4200, 1818, 'https://www.nlsa.ac.za',
  'South Africa’s national library, in Cape Town and Pretoria.', [OPEN]),
 ('asb-za', 'African Storybook', 'digital', 'Johannesburg', 'South Africa', AF, -26.1900, 28.0300, 2013, 'https://www.africanstorybook.org',
  'Openly licensed picture books for children in African languages.', [E('Read, translate or adapt a story', 'volunteer')]),
 ('knls', 'Kenya National Library Service', 'public', 'Nairobi', 'Kenya', AF, -1.2960, 36.8040, 1965, 'https://knls.ac.ke',
  'Kenya’s public library network, with branches across the country.', [OPEN]),
 ('camel', 'Camel Mobile Library, Garissa', 'community', 'Garissa', 'Kenya', AF, -0.4532, 39.6460, 1996, None,
  'Kenya National Library Service camels carry books to pastoralist settlements in north-eastern Kenya.', [E('Books by camel to settlements around Garissa', 'open')]),
 ('suleymaniye', 'Süleymaniye Manuscript Library', 'research', 'Istanbul', 'Turkey', AF, 41.0160, 28.9640, 1918, None,
  'One of the largest collections of Islamic manuscripts, in the madrasas of the Süleymaniye Mosque.', [E('Reading room for researchers', 'open')]),
 ('nli-il', 'National Library of Israel', 'national', 'Jerusalem', 'Israel', AF, 31.7760, 35.2010, 1892, 'https://www.nli.org.il',
  'Israel’s national library, in a new building by Herzog & de Meuron since 2023.', [OPEN, E('Digitised manuscripts and maps online', 'online')]),
 ('qnl', 'Qatar National Library', 'national', 'Doha', 'Qatar', AF, 25.3140, 51.4400, 2017, 'https://www.qnl.qa',
  'A national library in one open hall, with a sunken heritage library of manuscripts and maps.', [OPEN]),
 ('mbrl', 'Mohammed bin Rashid Library', 'public', 'Dubai', 'United Arab Emirates', AF, 25.2330, 55.3460, 2022, 'https://www.mbrl.ae',
  'A library shaped like an open book stand (a rehal) on Dubai Creek.', [OPEN]),

 # Oceania
 ('nla', 'National Library of Australia', 'national', 'Canberra', 'Australia', OC, -35.2965, 149.1294, 1960, 'https://www.nla.gov.au',
  'Australia’s national library, on Lake Burley Griffin, home of Trove.', [E('Trove: correct digitised newspaper text', 'volunteer', u='https://trove.nla.gov.au'), E('Exhibitions', 'exhibition')]),
 ('slv', 'State Library Victoria', 'public', 'Melbourne', 'Australia', OC, -37.8098, 144.9652, 1854, 'https://www.slv.vic.gov.au',
  'One of the oldest free public libraries in the world, with the domed La Trobe Reading Room.', [OPEN, E('Exhibitions', 'exhibition')]),
 ('slnsw', 'State Library of NSW', 'research', 'Sydney', 'Australia', OC, -33.8662, 151.2131, 1826, 'https://www.sl.nsw.gov.au',
  'The oldest library in Australia, with the Mitchell Library reading room.', [OPEN, E('Exhibitions', 'exhibition')]),
 ('natlib-nz', 'National Library of New Zealand', 'national', 'Wellington', 'New Zealand', OC, -41.2770, 174.7790, 1965, 'https://natlib.govt.nz',
  'Home of He Tohu, the exhibition of Te Tiriti o Waitangi and other founding documents.', [E('He Tohu exhibition', 'exhibition'), E('Papers Past: historic newspapers online', 'online', u='https://paperspast.natlib.govt.nz')]),
 ('turanga', 'Tūranga', 'public', 'Christchurch', 'New Zealand', OC, -43.5305, 172.6366, 2018, 'https://my.christchurchcitylibraries.com',
  'Christchurch’s central library, rebuilt after the 2011 earthquake.', [OPEN]),
]

# Run by a government, public university or public body; everything else is private (foundations, trusts, families, non-profits, companies).
GOV = {'nli', 'khuda', 'raza', 'sarasvati', 'connemara', 'kscl', 'scl-blr', 'nlsiu', 'dpl', 'ndli', 'jaffna', 'ppl', 'ndl', 'nlc', 'tianyi', 'hkcl', 'nlk', 'nlb', 'perpusnas',
       'bl', 'bodleian', 'rylands', 'lob', 'tcd', 'bnf', 'dnb', 'stuttgart', 'kb', 'onb', 'vatican', 'laurenziana', 'joanina', 'bne', 'oodi', 'dokk1', 'sthlm', 'rsl',
       'loc', 'bpl', 'chicago', 'seattle', 'lac', 'tpl', 'calgary', 'vasconcelos', 'bnm', 'bnjm', 'arango', 'bnp', 'bnb', 'bnmm', 'bncl',
       'alexandrina', 'qarawiyyin', 'nlsa', 'knls', 'camel', 'suleymaniye', 'nli-il', 'qnl', 'mbrl', 'nla', 'slv', 'slnsw', 'natlib-nz', 'turanga'}

# Days observed by libraries everywhere.
DAYS = [
 E('Public Domain Day (1 January): a new year of books free to all', 'day', 1),
 E('#1Lib1Ref: librarians add citations to Wikipedia', 'day', 1, None, 'https://meta.wikimedia.org/wiki/The_Wikipedia_Library/1Lib1Ref'),
 E('Library Lovers’ Day (14 February)', 'day', 2),
 E('International Children’s Book Day (2 April)', 'day', 4),
 E('National Library Week (United States)', 'day', 4),
 E('World Book and Copyright Day (23 April)', 'day', 4, None, 'https://www.unesco.org/en/days/world-book-and-copyright'),
 E('IFLA World Library and Information Congress', 'day', 8, None, 'https://www.ifla.org'),
 E('National Librarians’ Day in India (12 August, S. R. Ranganathan’s birthday)', 'day', 8),
 E('International Literacy Day (8 September)', 'day', 9),
 E('International Day for Universal Access to Information (28 September)', 'day', 9),
 E('Banned Books Week', 'day', 10, None, 'https://bannedbooksweek.org'),
 E('International Open Access Week', 'day', 10, None, 'https://www.openaccessweek.org'),
 E('Libraries Week (United Kingdom)', 'day', 10),
 E('National Library Week in India (14–20 November)', 'day', 11),
]

# One thing each library keeps that a visitor would not expect: shown on the Treasures deck, Library of the day and the back of each card.
TREASURE = {
    'asb': 'A 14th-century manuscript of Dante’s Divine Comedy, which the society refused to sell to Mussolini.',
    'khuda': 'The Tarikh-i-Khandan-i-Timuriya, an illustrated history of Timur’s family signed by Mughal emperors.',
    'jaffna': 'Its own rebirth: some 97,000 books and manuscripts burned in 1981, and the library rose again in 2003.',
    'nlc': 'Oracle bones from the Shang dynasty, carved with some of the oldest Chinese writing, over 3,000 years old.',
    'tianyi': 'Ming-dynasty local gazetteers and civil examination lists, kept beside a pond dug against fire.',
    'bl': 'The Diamond Sutra of 868, the oldest dated printed book, and two original 1215 copies of Magna Carta.',
    'bodleian': 'Four 13th-century copies of Magna Carta, and Tolkien’s own drawings and manuscripts.',
    'rylands': 'Papyrus P52, a scrap of John’s Gospel and the oldest known fragment of the New Testament.',
    'tcd': 'The Book of Kells, a Gospel book painted by monks around the year 800.',
    'bnf': 'Jikji, printed in Korea in 1377, the oldest surviving book printed with movable metal type.',
    'onb': 'The Vienna Dioscurides, a 6th-century illustrated book of plants.',
    'stgall': 'The Plan of Saint Gall, the only surviving architectural drawing from the early Middle Ages.',
    'admont': 'Josef Stammel’s carved Four Last Things: Death, Judgement, Hell and Heaven.',
    'vatican': 'Codex Vaticanus, one of the oldest nearly complete Bibles, from the 4th century.',
    'laurenziana': 'The Codex Amiatinus, the oldest surviving complete Latin Bible, made in England around 700.',
    'joanina': 'A colony of bats that comes out at night to eat the insects that would eat the books.',
    'loc': 'Thomas Jefferson’s library, bought in 1815 after the British burned the Capitol.',
    'folger': '82 copies of the 1623 First Folio, the largest collection of it in the world.',
    'nypl': 'The real Winnie-the-Pooh, Eeyore, Piglet, Kanga and Tigger, Christopher Robin Milne’s toys.',
    'schomburg': 'The ashes of Langston Hughes, under a river-patterned floor in its atrium.',
    'morgan': 'Three Gutenberg Bibles, more than any other collection.',
    'beinecke': 'The Voynich manuscript, written in a script no one has been able to read.',
    'ia': 'The Wayback Machine: hundreds of billions of web pages saved since 1996.',
    'pg': 'Its first ebook, typed in 1971: the US Declaration of Independence.',
    'lfl': 'The first one, built in 2009 as a tiny one-room schoolhouse in memory of a teacher.',
    'vasconcelos': 'Mátrix Móvil, Gabriel Orozco’s whale skeleton drawn over in graphite, hanging in the hall.',
    'biblioburro': 'Two donkeys, Alfa and Beto.',
    'alexandrina': 'A backup copy of the Internet Archive’s Wayback Machine.',
    'qarawiyyin': 'Manuscripts that include a 9th-century Quran written in Kufic script on camel skin.',
    'haidara': 'Manuscripts on astronomy, medicine and law, carried out of Timbuktu in sacks in 2012.',
    'nli-il': 'Isaac Newton’s papers on theology and the end of days.',
    'slv': 'Ned Kelly’s armour.',
    'natlib-nz': 'Te Tiriti o Waitangi, the 1840 treaty between Māori chiefs and the British Crown.',
}

APPROX = {'noolaham': 'country', 'pg': 'country', 'biblioburro': 'state', 'camel': 'region'}

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    for r in rows:
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert (r['lat'] is None) == (r['lon'] is None) and (r['lat'] is None or (-90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180)), r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'libraries': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'libraries', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/libraries.json')
