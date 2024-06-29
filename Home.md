<div align="center">
<pre>
$$\   $$\                                   $$$$$$$$\                     $$\           
$$ | $$  |                                  \__$$  __|                    $$ |          
$$ |$$  / $$$$$$\$$$$\   $$$$$$\   $$$$$$\     $$ |    $$$$$$\   $$$$$$\  $$ | $$$$$$$\ 
$$$$$  /  $$  _$$  _$$\ $$  __$$\ $$  __$$\    $$ |   $$  __$$\ $$  __$$\ $$ |$$  _____|
$$  $$<   $$ / $$ / $$ |$$$$$$$$ |$$ |  \__|   $$ |   $$ /  $$ |$$ /  $$ |$$ |\$$$$$$\  
$$ |\$$\  $$ | $$ | $$ |$$   ____|$$ |         $$ |   $$ |  $$ |$$ |  $$ |$$ | \____$$\ 
$$ | \$$\ $$ | $$ | $$ |\$$$$$$$\ $$ |         $$ |   \$$$$$$  |\$$$$$$  |$$ |$$$$$$$  |
\__|  \__|\__| \__| \__| \_______|\__|         \__|    \______/  \______/ \__|\_______/ 
</pre>
</div>

There are several commands from KmerTools to help you build your computational pipeline. To get started run the help command.

`kmetools --help`

You should see the following output

```bash
kmertools: DNA vectorisation

k-mer based vectorisation for DNA sequences for
metagenomics and AI/ML applications

Usage: kmertools <COMMAND>

Commands:
  comp  Generate sequence composition based features
  cov   Generates coverage histogram based on the reads
  min   Bin reads using minimisers
  ctr   Count k-mers
  help  Print this message or the help of the given subcommand(s)

Options:
  -h, --help
          Print help (see a summary with '-h')

  -V, --version
          Print version
```

# Modes

1. [Composition computations (`comp`)](./Composition-computations)
2. [Coverage computations (`cov`)](./Coverage-computations)
3. [Minimiser computations (`min`)](./Minimiser-computations)
4. [K-mer counting (`ctr`)](./K-mer-counter)

# Citations

Use the CFF citation in GitHub from the main repository. 

Following is the citation for coverage histograms.

```bib
@article{wickramarachchi2020metabcc,
  title={Metabcc-lr: meta genomics b inning by c overage and c omposition for l ong r eads},
  author={Wickramarachchi, Anuradha and Mallawaarachchi, Vijini and Rajan, Vaibhav and Lin, Yu},
  journal={Bioinformatics},
  volume={36},
  number={Supplement\_1},
  pages={i3--i11},
  year={2020},
  publisher={Oxford University Press}
}
```

## Authors

* Anuradha Wickramarachchi [https://anuradhawick.com](https://anuradhawick.com)
* Vijini Mallawaarachchi [https://vijinimallawaarachchi.com](https://vijinimallawaarachchi.com)

## Support and contributions

Please get in touch via author websites or GitHub issues. Thanks!
